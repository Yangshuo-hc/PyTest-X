param(
    [ValidateSet("server", "test", "test-api", "test-ui", "ui-live", "ui-live-all", "one", "allure", "help")]
    [string]$Action = "help",

    [string]$Keyword = "test_add_to_cart_flow",

    [string]$TestPath = "testcases/ui/test_shop_ui.py",

    [string]$BindHost = "127.0.0.1",

    [int]$Port = 8000,

    [int]$SlowMo = 2000
)

$ErrorActionPreference = "Stop"

function Write-Usage {
    Write-Host "PyTest-X commands:" -ForegroundColor Cyan
    Write-Host "  .\scripts\dev.ps1 -Action server"
    Write-Host "  .\scripts\dev.ps1 -Action test"
    Write-Host "  .\scripts\dev.ps1 -Action test-api"
    Write-Host "  .\scripts\dev.ps1 -Action test-ui"
    Write-Host "  .\scripts\dev.ps1 -Action ui-live"
    Write-Host "  .\scripts\dev.ps1 -Action ui-live-all"
    Write-Host "  .\scripts\dev.ps1 -Action one -TestPath testcases/ui/test_shop_ui.py -Keyword test_add_to_cart_flow"
    Write-Host "  .\scripts\dev.ps1 -Action allure"
}

function Invoke-ProjectCommand {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Command
    )

    Write-Host ">> $Command" -ForegroundColor Yellow
    Invoke-Expression $Command
}

switch ($Action) {
    "server" {
        Invoke-ProjectCommand "python -m uvicorn shop_app.main:app --host $BindHost --port $Port"
    }

    "test" {
        Invoke-ProjectCommand "pytest"
    }

    "test-api" {
        Invoke-ProjectCommand "pytest testcases/api"
    }

    "test-ui" {
        Invoke-ProjectCommand "pytest testcases/ui"
    }

    "ui-live" {
        Invoke-ProjectCommand "pytest testcases/ui/test_shop_ui.py -k test_add_to_cart_flow --headed --slowmo $SlowMo"
    }

    "ui-live-all" {
        Invoke-ProjectCommand "pytest testcases/ui --headed --slowmo $SlowMo"
    }

    "one" {
        Invoke-ProjectCommand "pytest $TestPath -k $Keyword"
    }

    "allure" {
        Invoke-ProjectCommand "allure serve reports/temp_json"
    }

    default {
        Write-Usage
    }
}
