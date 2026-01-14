# Windows Startup Script for Frontend
# Run React development server

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host "  PAM Prediction System - Frontend Setup" -ForegroundColor Yellow
Write-Host ("=" * 70) -ForegroundColor Cyan

# Navigate to frontend directory
Set-Location -Path (Join-Path $PSScriptRoot "frontend")

Write-Host "`n[1/2] Installing Node.js dependencies..." -ForegroundColor Cyan
Write-Host "This may take a minute...`n" -ForegroundColor Yellow

npm install

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Dependencies installed!" -ForegroundColor Green
    
    Write-Host "`n[2/2] Starting React development server..." -ForegroundColor Cyan
    Write-Host "Frontend will be available at: http://localhost:3000" -ForegroundColor Green
    Write-Host "Browser should open automatically`n" -ForegroundColor Green
    Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow
    
    npm run dev
} else {
    Write-Host "`n❌ npm install failed!" -ForegroundColor Red
    Write-Host "Try running: npm cache clean --force" -ForegroundColor Yellow
    exit 1
}
