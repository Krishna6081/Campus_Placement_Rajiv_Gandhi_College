# Quick Fix Script for Template Loading
# Run this in PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Fixing College Template Loading Issue" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verify templates exist
Write-Host "Checking templates..." -ForegroundColor Yellow
$templates = Get-ChildItem -Path "college\templates\college" -Filter "*.html"
Write-Host "Found $($templates.Count) templates:" -ForegroundColor Green
$templates | ForEach-Object { Write-Host "  ✓ $_" -ForegroundColor Green }
Write-Host ""

# Check if college app is in settings
Write-Host "Verifying college app in INSTALLED_APPS..." -ForegroundColor Yellow
$settingsContent = Get-Content "campus_placement\settings.py" -Raw
if ($settingsContent -match "college\.apps\.CollegeConfig") {
    Write-Host "  ✓ College app is registered" -ForegroundColor Green
} else {
    Write-Host "  ✗ College app NOT found in INSTALLED_APPS!" -ForegroundColor Red
}
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "ACTION REQUIRED:" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "You have multiple Django servers running." -ForegroundColor Red
Write-Host "They haven't reloaded to recognize the college app." -ForegroundColor Red
Write-Host ""
Write-Host "STEPS TO FIX:" -ForegroundColor Yellow
Write-Host "1. Go to EACH terminal running 'python manage.py runserver'" -ForegroundColor White
Write-Host "2. Press Ctrl+C to stop each one" -ForegroundColor White
Write-Host "3. Run ONE fresh server:" -ForegroundColor White
Write-Host "   python manage.py runserver" -ForegroundColor Cyan
Write-Host ""
Write-Host "Then try: http://127.0.0.1:8000/college/home/" -ForegroundColor Green
Write-Host ""
