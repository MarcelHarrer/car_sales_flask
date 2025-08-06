@echo off
echo Setting up Car Sales Flask Application...

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt

REM Set environment variables
set FLASK_APP=app.py
set FLASK_ENV=development

REM Initialize database (if not already done)
echo Initializing database...
if not exist "migrations\" (
    flask db init
)

REM Create migration
flask db migrate -m "Initial migration"

REM Apply migration
flask db upgrade

echo Setup complete!
echo To start the application, run: python app.py
echo Make sure PostgreSQL is running and the database is configured in .env
pause
