$ErrorActionPreference = 'Stop'

function Write-McpResponse {
    param([Parameter(Mandatory = $true)]$Response)

    $json = ConvertTo-Json -InputObject $Response -Depth 10 -Compress
    [Console]::Out.WriteLine($json)
    [Console]::Out.Flush()
}

while ($null -ne ($line = [Console]::In.ReadLine())) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }

    try {
        $request = $line | ConvertFrom-Json
    } catch {
        Write-McpResponse @{
            jsonrpc = '2.0'
            id      = $null
            error   = @{ code = -32700; message = 'Parse error' }
        }
        continue
    }

    $hasId = $null -ne $request.PSObject.Properties['id']
    if (-not $hasId) { continue }

    $response = switch ($request.method) {
        'initialize' {
            @{
                jsonrpc = '2.0'
                id      = $request.id
                result  = @{
                    protocolVersion = '2024-11-05'
                    capabilities    = @{ tools = @{} }
                    serverInfo      = @{ name = 'pwsh-time'; version = '1.0.0' }
                }
            }
        }
        'ping' {
            @{ jsonrpc = '2.0'; id = $request.id; result = @{} }
        }
        'tools/list' {
            @{
                jsonrpc = '2.0'
                id      = $request.id
                result  = @{
                    tools = @(
                        @{
                            name        = 'get_time'
                            description = 'Returns the current local timestamp in ISO 8601 format, including its UTC offset.'
                            inputSchema = @{ type = 'object'; properties = @{} }
                        }
                    )
                }
            }
        }
        'tools/call' {
            if ($request.params.name -ne 'get_time') {
                @{
                    jsonrpc = '2.0'
                    id      = $request.id
                    result  = @{
                        content = @(@{ type = 'text'; text = "Unknown tool: $($request.params.name)" })
                        isError = $true
                    }
                }
            } else {
                $timestamp = [DateTimeOffset]::Now.ToString('o')
                @{
                    jsonrpc = '2.0'
                    id      = $request.id
                    result  = @{
                        content = @(@{ type = 'text'; text = $timestamp })
                    }
                }
            }
        }
        default {
            @{
                jsonrpc = '2.0'
                id      = $request.id
                error   = @{ code = -32601; message = 'Method not found' }
            }
        }
    }

    Write-McpResponse $response
}
