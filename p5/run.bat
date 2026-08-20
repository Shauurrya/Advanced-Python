@echo off
setlocal enabledelayedexpansion
title Stock Market Dashboard - Lab P5 Runner
cls

echo ======================================================================
echo           LAB P5: DOMAIN-BASED DATA EXCHANGE USING JSON ^& HTTP
echo                   Domain: Stock Market Dashboard
echo ======================================================================
echo.
echo [1] Launch Server and Run Client Demo
echo [2] Run Automated Unit Tests (11 test cases)
echo [3] Start Server only (interactive mode)
echo [4] Run Client only
echo [5] Exit
echo.
set /p choice="Enter option [1-5]: "

if "%choice%"=="1" goto run_full_demo
if "%choice%"=="2" goto run_tests
if "%choice%"=="3" goto run_server_only
if "%choice%"=="4" goto run_client_only
if "%choice%"=="5" goto end

echo Invalid option selected.
pause
goto end

:run_full_demo
echo.
echo [1/3] Starting Flask API Server in background...
start "StockAPIServer" /min cmd /c "python stock_dashboard.py"

echo [2/3] Waiting for server to initialize on http://127.0.0.1:5000...
timeout /t 2 >nul

echo [3/3] Executing Stock Client Demo...
echo.
python stock_client.py

echo.
echo Cleaning up background server process...
taskkill /FI "WINDOWTITLE eq StockAPIServer*" /F >nul 2>&1
echo Done.
echo.
pause
goto end

:run_tests
echo.
echo Running unittest suite for Stock Dashboard API...
echo.
python -m unittest test_stock_dashboard.py
echo.
pause
goto end

:run_server_only
echo.
echo Starting Flask Server on http://127.0.0.1:5000 (Press Ctrl+C to stop)...
echo.
python stock_dashboard.py
goto end

:run_client_only
echo.
echo Running Stock Client...
echo.
python stock_client.py
echo.
pause
goto end

:end
endlocal
