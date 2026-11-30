#Requires -Version 5.1
<#
    Проверка запросов и разбора JSON на локальном mock-сервере (без сети и TLS).
    Запуск: powershell -ExecutionPolicy Bypass -File tests\run-tests.ps1
#>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$exe = Join-Path $root 'dist\DeepSeekTray.exe'
if (-not (Test-Path $exe)) { $exe = Join-Path $root 'build-qmake\DeepSeekTray.exe' }
if (-not (Test-Path $exe)) { throw 'Сначала соберите проект (build-qmake.bat).' }

$python = (Get-Command python).Source
$dataDir = Join-Path $root 'test-data'
Remove-Item $dataDir -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $dataDir | Out-Null

$env:DEEPSEEK_API_KEY = 'test-key'
$env:DSBAL_DATA_DIR = $dataDir
$env:PATH = "C:\Windows\System32;C:\Windows"

$config = @"
[settings]
refresh_minutes=5
low_balance_threshold=10
currency=auto
provider=deepseek

[providers.deepseek]
type=deepseek
title=DeepSeek
url=http://127.0.0.1:8765/user/balance
key=test-key
enabled=true

[providers.kimi]
type=moonshot
title=Kimi
url=http://127.0.0.1:8765/v1/users/me/balance
key=test-key
enabled=true
"@
[System.IO.File]::WriteAllText((Join-Path $dataDir 'config.ini'), $config, (New-Object System.Text.UTF8Encoding($false)))

$mock = Start-Process -FilePath $python -ArgumentList (Join-Path $PSScriptRoot 'mock_api.py') -PassThru -WindowStyle Hidden
Start-Sleep -Milliseconds 900

$failed = 0
function Invoke-Case {
    param(
        [string]$Name,
        [string[]]$ExtraArgs,
        [int]$ExpectedExit,
        [string[]]$ExpectOut
    )
    $out = & $exe @ExtraArgs 2>&1 | Out-String
    $code = $LASTEXITCODE
    $ok = ($code -eq $ExpectedExit)
    foreach ($fragment in $ExpectOut) {
        if ($out -notmatch [regex]::Escape($fragment)) { $ok = $false }
    }
    if ($ok) { Write-Host "  [ok]   $Name" -ForegroundColor Green }
    else {
        Write-Host "  [FAIL] $Name (exit=$code)`n$out" -ForegroundColor Red
        $script:failed++
    }
}

try {
    Write-Host 'Проверки:'
    Invoke-Case 'deepseek 200' @('--check', '--url', 'http://127.0.0.1:8765/user/balance') 0 @('available=1', '44.10 CNY', '2.24 USD', 'display=CNY')
    Invoke-Case 'deepseek 200, обратный порядок' @('--check', '--url', 'http://127.0.0.1:8765/user/balance-reversed') 0 @('display=CNY')
    Invoke-Case 'deepseek 401' @('--check', '--url', 'http://127.0.0.1:8765/unauth') 4 @('401')
    Invoke-Case 'deepseek 500' @('--check', '--url', 'http://127.0.0.1:8765/boom') 1 @('500')
    Invoke-Case 'kimi (moonshot) 200' @('--check', '--provider', 'kimi') 0 @('available=1', '49.59 USD', '46.59', '3.00')
    Invoke-Case 'kimi 401' @('--check', '--provider', 'kimi', '--url', 'http://127.0.0.1:8765/unauth') 4 @('401')

    foreach ($cache in 'last-balance-deepseek.json', 'last-balance-kimi.json') {
        if (Test-Path (Join-Path $dataDir $cache)) {
            Write-Host "  [ok]   $cache сохранён" -ForegroundColor Green
        } else {
            Write-Host "  [FAIL] $cache не создан" -ForegroundColor Red
            $failed++
        }
    }
}
finally {
    Stop-Process -Id $mock.Id -Force -ErrorAction SilentlyContinue
}

if ($failed -gt 0) { Write-Host "$failed проверок провалено" -ForegroundColor Red; exit 1 }
Write-Host 'Все проверки пройдены.' -ForegroundColor Green
