$ErrorActionPreference = "Stop"

$projectRoot = $PSScriptRoot
$reportDir = Join-Path $projectRoot "reports"
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportPath = Join-Path $reportDir "api-test-$timestamp.html"

New-Item -ItemType Directory -Force -Path $reportDir | Out-Null

Push-Location $projectRoot

try {
    Write-Host "开始运行 Tigshop 接口测试..." -ForegroundColor Cyan

    python -m pytest -v `
        --html=$reportPath `
        --self-contained-html

    $exitCode = $LASTEXITCODE

    Write-Host ""
    Write-Host "测试报告：$reportPath" -ForegroundColor Cyan

    if ($exitCode -eq 0) {
        Write-Host "测试全部通过" -ForegroundColor Green
    }
    else {
        Write-Host "测试存在失败，退出码：$exitCode" -ForegroundColor Red
    }
}
finally {
    Pop-Location
}

exit $exitCode