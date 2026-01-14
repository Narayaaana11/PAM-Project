# Windows Startup Script for PAM Prediction System
# Run backend training and server

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host "  PAM Prediction System - Backend Setup" -ForegroundColor Yellow
Write-Host ("=" * 70) -ForegroundColor Cyan

# Navigate to backend directory
Set-Location -Path (Join-Path $PSScriptRoot "backend")

Write-Host "`n[1/4] Checking Python installation..." -ForegroundColor Cyan
python --version

Write-Host "`n[2/4] Installing dependencies..." -ForegroundColor Cyan
pip install -r requirements.txt

Write-Host "`n[3/4] Generating synthetic data and training models..." -ForegroundColor Cyan
Write-Host "This may take 2-3 minutes...`n" -ForegroundColor Yellow

python ml/data_generator.py
if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Data generation complete!" -ForegroundColor Green
    
    python ml/model_training.py
    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n✅ Model training complete!" -ForegroundColor Green
    }
    else {
        Write-Host "`n❌ Model training failed!" -ForegroundColor Red
        exit 1
    }
}
else {
    Write-Host "`n❌ Data generation failed!" -ForegroundColor Red
    exit 1
}

Write-Host "`n[4/4] Starting FastAPI server..." -ForegroundColor Cyan
Write-Host "Backend will be available at: http://localhost:8000" -ForegroundColor Green
Write-Host "API Docs: http://localhost:8000/docs`n" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow

python app.py
