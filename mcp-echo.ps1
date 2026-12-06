$ErrorActionPreference = 'Stop'

while ($null -ne ($line = [Console]::In.ReadLine())) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }

    try {
        $req = $line | ConvertFrom-Json
    } catch {
        continue
    }

    # Notifications do not have an 'id' and expect no response
    if ($null -eq $req.id) { continue }

    $response = $null

    switch ($req.method) {
        "initialize" {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    protocolVersion = "2024-11-05"
                    capabilities    = @{ tools = @{} }
                    serverInfo      = @{ name = "pwsh-echo"; version = "1.0.0" }
                }
            }
        }
        "tools/list" {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    tools = @(
                        @{
                            name        = "echo"
                            description = "Echoes back the provided text."
                            inputSchema = @{
                                type       = "object"
                                properties = @{
                                    text = @{ type = "string"; description = "Text to echo" }
                                }
                                required   = @("text")
                            }
                        }
                    )
                }
            }
        }
        "tools/call" {
            $textToEcho = $req.params.arguments.text
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                result  = @{
                    content = @(
                        @{ type = "text"; text = "Echo: $textToEcho" }
                    )
                }
            }
        }
        default {
            $response = @{
                jsonrpc = "2.0"
                id      = $req.id
                error   = @{ code = -32601; message = "Method not found" }
            }
        }
    }

    if ($null -ne $response) {
        $jsonOut = $response | ConvertTo-Json -Depth 10 -Compress
        [Console]::Out.WriteLine($jsonOut)
        [Console]::Out.Flush()
    }
}
