@echo off
echo ========================================
echo    AlgoPlayground Local Setup
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
cd user_service
pip install -r requirements.txt
echo.

echo Step 2: Testing the system...
cd ..
python test_complete.py
echo.

if %ERRORLEVEL% NEQ 0 (
    echo ❌ Tests failed. Please check the errors above.
    pause
    exit /b 1
)

echo Step 3: Starting FastAPI Backend...
cd user_service
start "Backend Server" cmd /k "python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"
echo.

echo Step 4: Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Step 5: Starting React Frontend...
cd ..\frontend
npm install
start "Frontend Server" cmd /k "npm start"
echo.

echo ========================================
echo    Setup Complete!
echo ========================================
echo.
echo Backend API: http://localhost:8000
echo Frontend UI: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Database: SQLite (algo_playground.db)
echo.
echo Press any key to exit...
pause > nul
