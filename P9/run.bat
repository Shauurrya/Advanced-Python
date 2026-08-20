@echo off
setlocal enabledelayedexpansion
title Stock Market Dashboard - NumPy Practical P9
cls
echo ======================================================================
echo           P9: NUMPY TASKS - STOCK MARKET DASHBOARD
echo ======================================================================
echo [1] Launch Interactive UI Dashboard
echo [2] Run Terminal CLI Operations ^& Visualizations
echo [3] Run Automated Test Suite (7 Unit Tests)
echo [4] Exit
echo.
set /p choice="Enter choice [1-4]: "
if "%choice%"=="1" goto run_ui
if "%choice%"=="2" goto run_cli
if "%choice%"=="3" goto run_tests
if "%choice%"=="4" goto end
echo Invalid selection.
pause
goto end
:run_ui
cls
echo Starting Interactive Stock Market NumPy Dashboard UI...
python P9.py
goto end
:run_cli
cls
echo Running NumPy Operations ^& Visualizations in CLI mode...
python P9.py --cli
pause
goto end
:run_tests
cls
echo Running automated unit tests for NumPy tasks...
python -m unittest test_p9.py
pause
goto end
:end
endlocal
