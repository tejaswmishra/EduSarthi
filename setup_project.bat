@echo off
echo Setting up TimetableScheduler Project...
echo.

echo Step 1: Cloning repository...
git clone https://github.com/PROxZIMA/TimetableScheduler.git
if %errorlevel% neq 0 (
    echo Error: Failed to clone repository. Please check your internet connection.
    pause
    exit /b 1
)

echo.
echo Step 2: Navigating to project directory...
cd TimetableScheduler

echo.
echo Step 3: Creating virtual environment...
python -m venv venv

echo.
echo Step 4: Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Step 5: Installing dependencies...
pip install -r requirements.txt

echo.
echo Step 6: Setting up database...
python manage.py migrate

echo.
echo Step 7: Creating superuser (optional)...
echo You can skip this step by pressing Ctrl+C
python manage.py createsuperuser

echo.
echo Step 8: Starting development server...
echo The server will start at http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server
python manage.py runserver

pause


