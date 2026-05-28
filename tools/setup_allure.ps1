$allureVersion = "2.30.0"
$allureDir = "$PSScriptRoot\allure"

if (Test-Path "$allureDir\bin\allure.bat") {
    Write-Host "Allure $allureVersion already installed at: $allureDir"
    exit 0
}

$url = "https://github.com/allure-framework/allure2/releases/download/$allureVersion/allure-$allureVersion.zip"
$zip = "$env:TEMP\allure-$allureVersion.zip"

Write-Host "Downloading Allure $allureVersion..."
Invoke-WebRequest -Uri $url -OutFile $zip -UseBasicParsing

Write-Host "Extracting..."
$tmpDir = "$env:TEMP\allure-extract-$allureVersion"
Expand-Archive -Path $zip -DestinationPath $tmpDir -Force
Move-Item "$tmpDir\allure-$allureVersion" $allureDir

Remove-Item $zip
Remove-Item $tmpDir -Recurse -Force

Write-Host "Done. Allure installed to: $allureDir"
Write-Host "Run tests and then: .\report.ps1"
