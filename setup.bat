@echo off
REM Smart Legal Assistant - Setup Script for Windows
REM This script sets up the Django project and runs initial migrations

echo.
echo ============================================
echo Smart Legal Assistant - Setup Script
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/5] Creating database...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Failed to create database
    pause
    exit /b 1
)

echo.
echo [3/5] Creating superuser (Admin)...
echo Please enter superuser details:
python manage.py createsuperuser
if errorlevel 1 (
    echo WARNING: Failed to create superuser. You can do this later.
)

echo.
echo [4/5] Initializing complaint types...
python setup.py
if errorlevel 1 (
    echo WARNING: Failed to initialize complaint types
)

echo.
echo [5/5] Collecting static files...
python manage.py collectstatic --noinput

echo.
echo ============================================
echo Setup Complete!
echo ============================================
echo.
echo To start the development server, run:
echo   python manage.py runserver
echo.
echo Then open your browser to:
echo   http://127.0.0.1:8000
echo.
echo Admin panel: http://127.0.0.1:8000/admin/
echo.
pause
