# PowerShell runner — alternative to Makefile on Windows
param(
    [string]$Env = "local",
    [string]$Suite = "all",   # all | ui | api | smoke | regression
    [switch]$Parallel,
    [switch]$Allure
)

$env:TEST_ENV = $Env

$args = @("tests/")

switch ($Suite) {
    "ui"         { $args = @("tests/ui/", "-m", "ui") }
    "api"        { $args = @("tests/api/", "-m", "api") }
    "smoke"      { $args = @("-m", "smoke") }
    "regression" { $args = @("-m", "regression") }
}

if ($Parallel) { $args += @("-n", "auto") }

Write-Host "Running: pytest $args (env=$Env)" -ForegroundColor Cyan
pytest @args

if ($Allure) {
    Write-Host "`nOpening Allure report..." -ForegroundColor Green
    allure serve allure-results
}
