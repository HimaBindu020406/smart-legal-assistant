#!/bin/bash
# Smart Legal Assistant - Setup Script for Linux/Mac

echo ""
echo "============================================"
echo "Smart Legal Assistant - Setup Script"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ first"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "[2/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "[3/5] Creating database..."
python manage.py makemigrations
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create database"
    exit 1
fi

echo ""
echo "[4/5] Creating superuser (Admin)..."
echo "Please enter superuser details:"
python manage.py createsuperuser

echo ""
echo "[5/5] Initializing complaint types..."
python setup.py

echo ""
echo "============================================"
echo "Setup Complete!"
echo "============================================"
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To start the development server, run:"
echo "  python manage.py runserver"
echo ""
echo "Then open your browser to:"
echo "  http://127.0.0.1:8000"
echo ""
echo "Admin panel: http://127.0.0.1:8000/admin/"
echo ""
