$allureBin = "$PSScriptRoot\tools\allure\bin\allure.bat"

if (-not (Test-Path $allureBin)) {
    Write-Host "Allure not found. Run once: .\tools\setup_allure.ps1"
    exit 1
}

& $allureBin serve allure-results
