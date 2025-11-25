# English Speaking Evaluation Assistant - Start Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "English Speaking Evaluation Assistant" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Python is not installed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Check if packages are installed
Write-Host "Checking required packages..." -ForegroundColor Yellow
try {
    python -c "import streamlit" 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "Packages not installed"
    }
    Write-Host "✅ Packages installed" -ForegroundColor Green
} catch {
    Write-Host "⚠️ Required packages not installed" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Installing packages now..." -ForegroundColor Yellow
    Write-Host ""
    
    pip install -r requirements.txt
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "❌ ERROR: Failed to install packages!" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    
    Write-Host ""
    Write-Host "✅ Packages installed successfully!" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting application..." -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The application will open in your browser at:" -ForegroundColor Yellow
Write-Host "http://localhost:8501" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the application
streamlit run app.py
