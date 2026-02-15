@echo off
echo ============================================
echo COLLEGE APP - SERVER RESTART SCRIPT
echo ============================================
echo.
echo This script will help you properly restart Django
echo to fix the template loading issue.
echo.
echo CURRENT ISSUE:
echo - You have 3 Django servers running
echo - They started BEFORE the college app existed
echo - They don't recognize college/templates/ directory
echo.
echo ============================================
echo.
pause
echo.
echo STEP 1: Stop all servers
echo ============================================
echo.
echo Please:
echo 1. Go to EACH terminal with "python manage.py runserver"  
echo 2. Press Ctrl+C in EACH one
echo 3. Wait for all to stop
echo.
pause
echo.
echo STEP 2: Verify college app
echo ============================================
python manage.py check
echo.
if %ERRORLEVEL% EQU 0 (
    echo ✓ Django configuration is valid
) else (
    echo ✗ Django configuration has errors
    pause
    exit /b 1
)
echo.
echo STEP 3: Starting fresh server...
echo ============================================
echo.
echo Starting Django development server...
echo The college module should now load correctly!
echo.
echo Test at: http://127.0.0.1:8000/college/home/
echo.
python manage.py runserver
