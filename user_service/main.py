from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router  # Your existing auth router
from database import engine, Base

# Import strategy router and model
from strategy_service import router as strategy_router, Strategy
from backtest_service import router as backtest_router
from database import User

app = FastAPI(title="AlgoPlayground User + Strategy Service")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(strategy_router, prefix="/strategies", tags=["Strategies"])
app.include_router(backtest_router, prefix="/backtest", tags=["Backtesting"])

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def read_root():
    return {"message": "AlgoPlayground User & Strategy Service running"}
