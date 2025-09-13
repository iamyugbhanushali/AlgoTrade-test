@echo off
echo ========================================
echo    AlgoPlayground Complete Setup
echo ========================================
echo.

echo Step 1: Setting up Python environment...
cd user_service
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.

echo Step 2: Creating database tables...
python -c "import asyncio; from database import engine, Base; from strategy_service import Strategy; from auth import User; async def create_tables(): async with engine.begin() as conn: await conn.run_sync(Base.metadata.create_all); print('✅ Database tables created successfully!'); asyncio.run(create_tables())"
echo.

echo Step 3: Starting FastAPI Backend...
start "Backend Server" cmd /k "cd user_service && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"
echo.

echo Step 4: Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo Step 5: Setting up React Frontend...
cd ..\frontend
npm install
echo.

echo Step 6: Starting React Frontend...
start "Frontend Server" cmd /k "cd frontend && npm start"
echo.

echo ========================================
echo    Setup Complete!
echo ========================================
echo.
echo Backend API: http://localhost:8000
echo Frontend UI: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit...
pause > nul
