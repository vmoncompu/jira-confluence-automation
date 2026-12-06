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
                    serverInfo      = @{ name = 'pwsh-calclulate'; version = '1.0.0' }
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
                            name        = 'calclulate'
                            description = 'Performs addition, subtraction, multiplication, or division on two numbers.'
                            inputSchema = @{
                                type       = 'object'
                                properties = @{
                                    operation = @{
                                        type = 'string'
                                        enum = @('add', 'subtract', 'multiply', 'divide')
                                        description = 'Arithmetic operation to perform.'
                                    }
                                    a = @{ type = 'number'; description = 'First operand.' }
                                    b = @{ type = 'number'; description = 'Second operand.' }
                                }
                                required   = @('operation', 'a', 'b')
                            }
                        }
                    )
                }
            }
        }
        'tools/call' {
            $arguments = $request.params.arguments
            $operation = [string]$arguments.operation
            $a = 0.0
            $b = 0.0
            $errorMessage = $null

            if ($request.params.name -ne 'calclulate') {
                $errorMessage = "Unknown tool: $($request.params.name)"
            } elseif (-not [double]::TryParse([string]$arguments.a, [ref]$a) -or
                      -not [double]::TryParse([string]$arguments.b, [ref]$b)) {
                $errorMessage = 'Both operands must be valid numbers.'
            } else {
                switch ($operation) {
                    'add'      { $result = $a + $b }
                    'subtract' { $result = $a - $b }
                    'multiply' { $result = $a * $b }
                    'divide' {
                        if ($b -eq 0) {
                            $errorMessage = 'Division by zero is not allowed.'
                        } else {
                            $result = $a / $b
                        }
                    }
                    default { $errorMessage = "Unsupported operation: $operation" }
                }
            }

            if ($null -ne $errorMessage) {
                @{
                    jsonrpc = '2.0'
                    id      = $request.id
                    result  = @{
                        content = @(@{ type = 'text'; text = $errorMessage })
                        isError = $true
                    }
                }
            } else {
                @{
                    jsonrpc = '2.0'
                    id      = $request.id
                    result  = @{
                        content = @(@{ type = 'text'; text = [string]$result })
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
