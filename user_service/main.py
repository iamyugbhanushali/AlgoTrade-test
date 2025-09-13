from fastapi import FastAPI
from auth import router as auth_router  # Your existing auth router
from database import engine, Base

# Import strategy router we will define below
from strategy_service import router as strategy_router

app = FastAPI(title="AlgoPlayground User + Strategy Service")

app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(strategy_router, prefix="/strategies", tags=["Strategies"])

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def read_root():
    return {"message": "AlgoPlayground User & Strategy Service running"}
