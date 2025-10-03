# TimetableScheduler Setup Instructions

## Prerequisites Installation

### 1. Install Python
- Download Python 3.8+ from https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Verify installation by running `python --version` in terminal

### 2. Install Git (if not already installed)
- Download from https://git-scm.com/download/win
- Install with default settings

## Project Setup (Run these commands after Python is installed)

### 1. Clone the Repository
```bash
git clone https://github.com/PROxZIMA/TimetableScheduler.git
cd TimetableScheduler
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up Database
```bash
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```

### 7. Access the Application
Open your browser and go to: http://127.0.0.1:8000/

## Project Overview

This is a Django-based timetable scheduler that uses genetic algorithms to generate university timetables. It satisfies both hard and soft constraints for scheduling.

### Hard Constraints:
- Unique class timing
- Course students <= room seating capacity
- Two classes don't have same room
- Class timing for each teacher is unique
- Teachers are allocated to their courses accordingly

### Soft Constraints:
- Classes are allocated according to section requirements
- All courses are according to their department
- Even distribution of course in a section per week

## Troubleshooting

If you encounter any issues:
1. Make sure Python is added to PATH
2. Use `python -m pip` instead of just `pip` if needed
3. Check that all dependencies are installed correctly
4. Ensure you're in the correct directory when running commands


