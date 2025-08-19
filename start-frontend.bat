@echo off
echo ========================================
echo    BookStore Frontend Starter
echo ========================================
echo.
echo Starting React Frontend...
echo.

cd frontend

echo Installing dependencies...
call npm install

if %errorlevel% neq 0 (
    echo Error installing dependencies!
    pause
    exit /b 1
)

echo.
echo Starting development server...
echo Frontend will be available at: http://localhost:3000
echo.
echo Make sure your Django backend is running on: http://localhost:8000
echo.

call npm start

pause

