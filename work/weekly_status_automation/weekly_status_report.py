import argparse
import base64
import html
import json
import os
import plistlib
import re
import smtplib
import ssl
import sys
from dataclasses import dataclass
from datetime import date, datetime
from email.message import EmailMessage
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


SCRIPT_DIR = Path(__file__).resolve().parent
STATE_FILE = SCRIPT_DIR / ".last_report.json"
LAUNCH_AGENT_LABEL = "com.local.jira-weekly-status"


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return

    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        key, separator, value = line.partition("=")
        key = key.strip()
        if not separator or not re.fullmatch(r"[A-Z][A-Z0-9_]*", key):
            raise ValueError(f"Invalid .env entry on line {line_number}")

        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        os.environ.setdefault(key, value)


@dataclass(frozen=True)
class Config:
    site_url: str
    api_email: str
    api_token: str
    board_id: int
    project_key: str
    confluence_space_id: str
    confluence_parent_id: str | None
    approver_email: str
    smtp_host: str
    smtp_port: int
    smtp_username: str
    smtp_password: str
    smtp_from: str
    timezone: ZoneInfo

    @classmethod
    def from_env(cls, *, require_publish_settings: bool = True) -> "Config":
        required = [
            "ATLASSIAN_SITE_URL",
            "ATLASSIAN_EMAIL",
            "ATLASSIAN_API_TOKEN",
            "JIRA_BOARD_ID",
            "JIRA_PROJECT_KEY",
        ]
        if require_publish_settings:
            required.extend(
                [
                    "CONFLUENCE_SPACE_ID",
                    "REPORT_APPROVER_EMAIL",
                    "SMTP_HOST",
                    "SMTP_PORT",
                    "SMTP_USERNAME",
                    "SMTP_PASSWORD",
                    "SMTP_FROM",
                ]
            )
        missing = [key for key in required if not os.environ.get(key)]
        if missing:
            raise ValueError(
                "Missing required settings in the environment or .env file: "
                + ", ".join(missing)
            )

        site_url = os.environ["ATLASSIAN_SITE_URL"].rstrip("/")
        parsed_site_url = urlsplit(site_url)
        if (
            parsed_site_url.scheme != "https"
            or not parsed_site_url.netloc
            or parsed_site_url.path not in {"", "/"}
            or parsed_site_url.query
            or parsed_site_url.fragment
        ):
            raise ValueError("ATLASSIAN_SITE_URL must be an HTTPS site URL without a path")

        try:
            board_id = int(os.environ["JIRA_BOARD_ID"])
        except ValueError as exc:
            raise ValueError("JIRA_BOARD_ID must be a positive integer") from exc
        if board_id < 1:
            raise ValueError("JIRA_BOARD_ID must be a positive integer")

        project_key = os.environ["JIRA_PROJECT_KEY"].strip().upper()
        if not re.fullmatch(r"[A-Z][A-Z0-9]+", project_key):
            raise ValueError("JIRA_PROJECT_KEY must be a valid Jira project key")

        try:
            smtp_port = int(os.environ.get("SMTP_PORT", "587"))
        except ValueError as exc:
            raise ValueError("SMTP_PORT must be between 1 and 65535") from exc
        if not 1 <= smtp_port <= 65535:
            raise ValueError("SMTP_PORT must be between 1 and 65535")

        confluence_parent_id = os.environ.get("CONFLUENCE_PARENT_ID", "").strip()
        if confluence_parent_id and not confluence_parent_id.isdigit():
            raise ValueError("CONFLUENCE_PARENT_ID must be numeric when provided")

        try:
            timezone = ZoneInfo(os.environ.get("REPORT_TIMEZONE", "Asia/Kolkata"))
        except ZoneInfoNotFoundError as exc:
            raise ValueError("REPORT_TIMEZONE must be a valid IANA timezone") from exc

        return cls(
            site_url=site_url,
            api_email=os.environ["ATLASSIAN_EMAIL"],
            api_token=os.environ["ATLASSIAN_API_TOKEN"],
            board_id=board_id,
            project_key=project_key,
            confluence_space_id=os.environ.get("CONFLUENCE_SPACE_ID", "").strip(),
            confluence_parent_id=confluence_parent_id or None,
            approver_email=os.environ.get("REPORT_APPROVER_EMAIL", ""),
            smtp_host=os.environ.get("SMTP_HOST", ""),
            smtp_port=smtp_port,
            smtp_username=os.environ.get("SMTP_USERNAME", ""),
            smtp_password=os.environ.get("SMTP_PASSWORD", ""),
            smtp_from=os.environ.get("SMTP_FROM", ""),
            timezone=timezone,
        )


class AtlassianApi:
    def __init__(self, config: Config):
        self.config = config
        credentials = f"{config.api_email}:{config.api_token}".encode("utf-8")
        self.authorization = "Basic " + base64.b64encode(credentials).decode("ascii")

    def request_json(
        self,
        path: str,
        *,
        params: dict[str, str] | None = None,
        payload: dict | None = None,
        method: str | None = None,
    ) -> dict:
        url = f"{self.config.site_url}{path}"
        if params:
            url = f"{url}?{urlencode(params)}"

        headers = {
            "Accept": "application/json",
            "Authorization": self.authorization,
        }
        data = None
        if payload is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(payload).encode("utf-8")

        request = Request(url, data=data, headers=headers, method=method)
        try:
            with urlopen(request, timeout=30) as response:
                body = response.read().decode("utf-8")
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:500]
            raise RuntimeError(
                f"Atlassian API request failed with HTTP {exc.code} for {path}: {detail}"
            ) from exc
        except URLError as exc:
            raise RuntimeError(f"Could not reach Atlassian API at {path}: {exc.reason}") from exc

        try:
            return json.loads(body)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Atlassian API returned invalid JSON for {path}") from exc


def get_all_sprints(api: AtlassianApi, board_id: int, state: str) -> list[dict]:
    sprints = []
    start_at = 0
    while True:
        page = api.request_json(
            f"/rest/agile/1.0/board/{board_id}/sprint",
            params={"state": state, "startAt": str(start_at), "maxResults": "50"},
        )
        values = page.get("values", [])
        sprints.extend(values)
        if page.get("isLast") or not values:
            return sprints
        start_at += len(values)
        if page.get("total") is not None and start_at >= page["total"]:
            return sprints


def _sprint_date(sprint: dict, *fields: str) -> str:
    for field in fields:
        value = sprint.get(field)
        if value:
            return str(value)
    return ""


def select_sprints(sprints: list[dict]) -> tuple[dict | None, dict | None]:
    active = [sprint for sprint in sprints if sprint.get("state") == "active"]
    closed = [sprint for sprint in sprints if sprint.get("state") == "closed"]
    future = [sprint for sprint in sprints if sprint.get("state") == "future"]

    current = max(
        active,
        key=lambda sprint: _sprint_date(sprint, "startDate", "endDate"),
        default=None,
    )
    if current is None:
        current = max(
            closed,
            key=lambda sprint: _sprint_date(sprint, "completeDate", "endDate", "startDate"),
            default=None,
        )

    upcoming = min(
        future,
        key=lambda sprint: _sprint_date(sprint, "startDate") or "9999",
        default=None,
    )
    return current, upcoming


def get_sprint_issues(api: AtlassianApi, board_id: int, sprint_id: int) -> list[dict]:
    issues = []
    start_at = 0
    fields = "summary,status,assignee,duedate,labels,priority,issuetype,flagged"
    while True:
        page = api.request_json(
            f"/rest/agile/1.0/board/{board_id}/sprint/{sprint_id}/issue",
            params={
                "startAt": str(start_at),
                "maxResults": "50",
                "fields": fields,
            },
        )
        values = page.get("issues", [])
        issues.extend(values)
        if page.get("isLast") or not values:
            return issues
        start_at += len(values)
        if page.get("total") is not None and start_at >= page["total"]:
            return issues


def _fields(issue: dict) -> dict:
    value = issue.get("fields", {})
    return value if isinstance(value, dict) else {}


def _status(issue: dict) -> str:
    status = _fields(issue).get("status") or {}
    return str(status.get("name") or "Unknown")


def _is_done(issue: dict) -> bool:
    status = _fields(issue).get("status") or {}
    category = status.get("statusCategory") or {}
    if str(category.get("key", "")).lower() == "done":
        return True
    return _status(issue).strip().lower() in {"done", "closed", "resolved", "complete"}


def _labels(issue: dict) -> set[str]:
    labels = _fields(issue).get("labels", [])
    return {str(label).strip().lower() for label in labels}


def _is_flagged(issue: dict) -> bool:
    flagged = _fields(issue).get("flagged")
    if isinstance(flagged, dict):
        return bool(flagged.get("value") or flagged.get("id"))
    if isinstance(flagged, list):
        return bool(flagged)
    return bool(flagged)


def _blocker_reasons(issue: dict) -> list[str]:
    labels = _labels(issue)
    reasons = []
    if _is_flagged(issue):
        reasons.append("flagged in Jira")
    if labels & {"blocker", "blocked"}:
        reasons.append("label: " + ", ".join(sorted(labels & {"blocker", "blocked"})))
    if "block" in _status(issue).lower():
        reasons.append("status: " + _status(issue))
    return reasons


def _risk_reasons(issue: dict, today: date) -> list[str]:
    fields = _fields(issue)
    labels = _labels(issue)
    reasons = []
    risk_labels = labels & {"risk", "at-risk", "at_risk"}
    if risk_labels:
        reasons.append("label: " + ", ".join(sorted(risk_labels)))

    due_date = fields.get("duedate")
    if due_date and not _is_done(issue):
        try:
            if date.fromisoformat(str(due_date)[:10]) < today:
                reasons.append(f"overdue since {str(due_date)[:10]}")
        except ValueError as exc:
            raise ValueError(
                f"Invalid due date for issue {issue.get('key', 'unknown')}: {due_date}"
            ) from exc
    return reasons


def _assignee(issue: dict) -> str:
    assignee = _fields(issue).get("assignee") or {}
    return str(assignee.get("displayName") or "Unassigned")


def _issue_description(issue: dict) -> str:
    key = str(issue.get("key") or "Unknown issue")
    summary = str(_fields(issue).get("summary") or "No summary")
    return f"{key} - {summary}"


def _issue_line(issue: dict, *, include_status: bool = False) -> str:
    details = []
    if include_status:
        details.append("status: " + _status(issue))
        details.append("assignee: " + _assignee(issue))
    suffix = " (" + "; ".join(details) + ")" if details else ""
    return _issue_description(issue) + suffix


def build_report(
    *,
    board_id: int,
    project_key: str,
    board_name: str,
    current_sprint: dict | None,
    current_issues: list[dict],
    next_sprint: dict | None,
    next_issues: list[dict],
    generated_at: datetime,
) -> str:
    today = generated_at.date()
    current_label = current_sprint.get("name", "No active or completed sprint") if current_sprint else "No active or completed sprint"
    current_dates = ""
    if current_sprint:
        start = str(current_sprint.get("startDate", ""))[:10]
        end = str(current_sprint.get("endDate", ""))[:10]
        if start or end:
            current_dates = f" ({start or '?'} to {end or '?'})"

    lines = [
        f"# Weekly Engineering Status - {today.isoformat()}",
        "",
        f"- Jira board: {board_name} (board {board_id})",
        f"- Project: {project_key}",
        f"- Sprint: {current_label}{current_dates}",
        f"- Generated: {generated_at.strftime('%Y-%m-%d %H:%M %Z')}",
        "",
        "## Completed Issues",
    ]
    completed = [issue for issue in current_issues if _is_done(issue)]
    lines.extend(
        f"- {_issue_line(issue)}"
        for issue in completed
    )
    if not completed:
        lines.append("- None found in the selected sprint.")

    lines.extend(["", "## In-Progress Items"])
    open_issues = [issue for issue in current_issues if not _is_done(issue)]
    lines.extend(
        f"- {_issue_line(issue, include_status=True)}"
        for issue in open_issues
    )
    if not open_issues:
        lines.append("- None found in the selected sprint.")

    lines.extend(["", "## Blockers"])
    blockers = []
    for issue in current_issues:
        reasons = _blocker_reasons(issue)
        if reasons:
            blockers.append((issue, reasons))
    lines.extend(
        f"- {_issue_line(issue)} - {', '.join(reasons)}"
        for issue, reasons in blockers
    )
    if not blockers:
        lines.append("- None identified from Jira flags, blocker labels, or status.")

    lines.extend(["", "## Risks"])
    risks = []
    for issue in current_issues:
        reasons = _risk_reasons(issue, today)
        if reasons:
            risks.append((issue, reasons))
    lines.extend(
        f"- {_issue_line(issue)} - {', '.join(reasons)}"
        for issue, reasons in risks
    )
    if not risks:
        lines.append("- None identified from risk labels or overdue dates.")

    lines.extend(["", "## Next Sprint Goals"])
    if next_sprint is None:
        lines.append("- No future sprint is scheduled on this board.")
    else:
        lines.append(f"- Sprint: {next_sprint.get('name', 'Unnamed sprint')}")
        goal = str(next_sprint.get("goal") or "").strip()
        lines.append(f"- Goal: {goal or 'No goal set in Jira.'}")
        if next_issues:
            lines.extend(f"- {_issue_line(issue)}" for issue in next_issues)
        else:
            lines.append("- No issues currently assigned to the future sprint.")

    return "\n".join(lines)


def markdown_to_storage(markdown: str) -> str:
    result = []
    list_open = False
    for line in markdown.splitlines():
        if line.startswith("#"):
            if list_open:
                result.append("</ul>")
                list_open = False
            level = min(len(line) - len(line.lstrip("#")), 6)
            title = line[level:].strip()
            result.append(f"<h{level}>{html.escape(title)}</h{level}>")
        elif line.startswith("- "):
            if not list_open:
                result.append("<ul>")
                list_open = True
            result.append(f"<li>{html.escape(line[2:])}</li>")
        else:
            if list_open:
                result.append("</ul>")
                list_open = False
            if line.strip():
                result.append(f"<p>{html.escape(line)}</p>")

    if list_open:
        result.append("</ul>")
    return "".join(result)


def send_approval_email(
    config: Config,
    *,
    report_title: str,
    page_url: str,
    generated_at: datetime,
) -> None:
    message = EmailMessage()
    message["Subject"] = f"Review requested: {report_title}"
    message["From"] = config.smtp_from
    message["To"] = config.approver_email
    message.set_content(
        "The weekly Jira status report draft is ready for review.\n\n"
        f"Report: {report_title}\n"
        f"Generated: {generated_at.strftime('%Y-%m-%d %H:%M %Z')}\n"
        f"Review and publish it in Confluence: {page_url}\n"
    )

    if config.smtp_port == 465:
        with smtplib.SMTP_SSL(
            config.smtp_host,
            config.smtp_port,
            timeout=30,
            context=ssl.create_default_context(),
        ) as server:
            server.login(config.smtp_username, config.smtp_password)
            server.send_message(message)
    else:
        with smtplib.SMTP(config.smtp_host, config.smtp_port, timeout=30) as server:
            server.ehlo()
            server.starttls(context=ssl.create_default_context())
            server.ehlo()
            server.login(config.smtp_username, config.smtp_password)
            server.send_message(message)


def create_confluence_draft(
    api: AtlassianApi,
    config: Config,
    *,
    title: str,
    report: str,
) -> tuple[str, str]:
    payload = {
        "spaceId": config.confluence_space_id,
        "status": "draft",
        "title": title,
        "body": {
            "representation": "storage",
            "value": markdown_to_storage(report),
        },
    }
    if config.confluence_parent_id:
        payload["parentId"] = config.confluence_parent_id

    response = api.request_json("/wiki/api/v2/pages", payload=payload, method="POST")
    page_id = str(response.get("id") or "")
    if not page_id:
        raise RuntimeError("Confluence created no draft page ID")

    webui = (response.get("_links") or {}).get("webui")
    if webui:
        page_url = webui if webui.startswith("http") else config.site_url + webui
    else:
        page_url = f"{config.site_url}/wiki/pages/viewpage.action?pageId={page_id}"
    return page_id, page_url


def _load_state() -> dict:
    if not STATE_FILE.exists():
        return {}
    try:
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Could not read report state file {STATE_FILE}") from exc
    if not isinstance(state, dict):
        raise RuntimeError(f"Report state file {STATE_FILE} must contain a JSON object")
    return state


def _save_state(report_date: date, page_id: str, page_url: str) -> None:
    temporary_path = STATE_FILE.with_suffix(".tmp")
    temporary_path.write_text(
        json.dumps(
            {"date": report_date.isoformat(), "page_id": page_id, "page_url": page_url},
            indent=2,
        ),
        encoding="utf-8",
    )
    temporary_path.replace(STATE_FILE)


def install_launch_agent() -> Path:
    home = Path.home()
    launch_agents = home / "Library" / "LaunchAgents"
    logs = home / "Library" / "Logs"
    launch_agents.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)

    plist_path = launch_agents / f"{LAUNCH_AGENT_LABEL}.plist"
    settings = {
        "Label": LAUNCH_AGENT_LABEL,
        "ProgramArguments": [sys.executable, str(Path(__file__).resolve())],
        "WorkingDirectory": str(SCRIPT_DIR),
        "StartCalendarInterval": {"Weekday": 0, "Hour": 17, "Minute": 0},
        "StandardOutPath": str(logs / "jira-weekly-status.log"),
        "StandardErrorPath": str(logs / "jira-weekly-status-error.log"),
    }
    plist_path.write_bytes(plistlib.dumps(settings))
    return plist_path


def run(dry_run: bool) -> None:
    load_dotenv(SCRIPT_DIR / ".env")
    config = Config.from_env(require_publish_settings=not dry_run)
    generated_at = datetime.now(config.timezone)
    today = generated_at.date()
    api = AtlassianApi(config)

    if not dry_run:
        state = _load_state()
    else:
        state = {}
    if not dry_run and state.get("date") == today.isoformat():
        page_url = str(state.get("page_url", ""))
        if not page_url:
            raise RuntimeError("Today's report state has no Confluence page URL")
        title = f"Weekly Engineering Status - {today.isoformat()}"
        print(f"Using today's existing draft: {page_url}")
        send_approval_email(
            config,
            report_title=title,
            page_url=page_url,
            generated_at=generated_at,
        )
        print(f"Review email sent to {config.approver_email}.")
        return

    board = api.request_json(f"/rest/agile/1.0/board/{config.board_id}")
    board_name = str(board.get("name") or f"Board {config.board_id}")
    sprints = []
    for sprint_state in ("active", "closed", "future"):
        sprints.extend(get_all_sprints(api, config.board_id, sprint_state))
    current_sprint, next_sprint = select_sprints(sprints)

    current_issues = (
        get_sprint_issues(api, config.board_id, int(current_sprint["id"]))
        if current_sprint
        else []
    )
    next_issues = (
        get_sprint_issues(api, config.board_id, int(next_sprint["id"]))
        if next_sprint
        else []
    )

    report = build_report(
        board_id=config.board_id,
        project_key=config.project_key,
        board_name=board_name,
        current_sprint=current_sprint,
        current_issues=current_issues,
        next_sprint=next_sprint,
        next_issues=next_issues,
        generated_at=generated_at,
    )
    if dry_run:
        print(report)
        return

    title = f"Weekly Engineering Status - {today.isoformat()}"
    page_id, page_url = create_confluence_draft(api, config, title=title, report=report)
    _save_state(today, page_id, page_url)
    print(f"Confluence draft created: {page_url}")
    send_approval_email(
        config,
        report_title=title,
        page_url=page_url,
        generated_at=generated_at,
    )
    print(f"Review email sent to {config.approver_email}.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a Jira sprint status report draft.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch Jira data and print the report without creating a page or sending email.",
    )
    parser.add_argument(
        "--install-launch-agent",
        action="store_true",
        help="Create a macOS LaunchAgent plist for Sundays at 5:00 PM local time.",
    )
    args = parser.parse_args()

    try:
        if args.install_launch_agent:
            load_dotenv(SCRIPT_DIR / ".env")
            Config.from_env()
            path = install_launch_agent()
            print(f"LaunchAgent created at {path}")
            print(
                "Load it with: launchctl bootstrap "
                f"gui/{os.getuid()} {path}"
            )
        else:
            run(args.dry_run)
    except (OSError, ValueError, RuntimeError, smtplib.SMTPException) as exc:
        print(f"Weekly status report failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
