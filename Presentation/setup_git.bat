@echo off
echo ===================================================
echo   GitHub Repository Setup for Streamlit App
echo ===================================================
echo.

where git >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Git is not installed or not added to system PATH.
    echo Please install Git from https://git-scm.com/downloads and try again.
    pause
    exit /b
)

echo [1/4] Initializing Git Repository...
git init

echo [2/4] Adding Project Files...
git add .

echo [3/4] Creating Initial Commit...
git commit -m "Initial commit: Student Marks Analysis Dashboard Streamlit App"

echo [4/4] Main Branch Setup...
git branch -M main

echo.
echo ===================================================
echo Git local setup complete!
echo Next Steps to Push to GitHub:
echo 1. Create a new repository on https://github.com/new
echo 2. Run the following command (replace with your repository URL):
echo    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
echo 3. Run: git push -u origin main
echo ===================================================
echo.
pause
