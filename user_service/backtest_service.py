from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import random

from auth_utils import get_current_user, get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

class BacktestRequest(BaseModel):
    strategy_id: str
    symbol: str = "AAPL"
    start_date: str = "2020-01-01"
    end_date: str = "2023-01-01"
    initial_capital: float = 10000.0

class BacktestResult(BaseModel):
    final_value: float
    total_return: float
    sharpe_ratio: float
    max_drawdown: float
    win_rate: float
    total_trades: int
    equity_curve: List[Dict[str, Any]]
    trades: List[Dict[str, Any]]

@router.post("/run", response_model=BacktestResult)
async def run_backtest(
    request: BacktestRequest,
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Run a backtest for a given strategy
    """
    try:
        # For now, we'll generate mock data
        # In a real implementation, this would:
        # 1. Fetch historical data for the symbol
        # 2. Apply the strategy rules
        # 3. Calculate performance metrics
        
        # Generate mock equity curve
        equity_curve = []
        start_value = request.initial_capital
        end_value = start_value * (1 + random.uniform(0.1, 0.5))  # 10-50% return
        
        days = 365  # 1 year of data
        start_date = datetime.strptime(request.start_date, "%Y-%m-%d")
        
        for i in range(days):
            current_date = start_date + timedelta(days=i)
            
            progress = i / days
            base_value = start_value + (end_value - start_value) * progress
            noise = random.uniform(-0.02, 0.02) * base_value
            value = max(base_value + noise, start_value * 0.8)
            
            equity_curve.append({
                "date": current_date.strftime("%Y-%m-%d"),
                "value": round(value, 2)
            })
        
        # Generate mock trades
        trades = []
        symbols = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
        
        for i in range(random.randint(10, 50)):
            trade_date = start_date + timedelta(days=i * 7)
            
            trades.append({
                "id": i + 1,
                "date": trade_date.strftime("%Y-%m-%d"),
                "symbol": random.choice(symbols),
                "action": random.choice(["BUY", "SELL"]),
                "quantity": random.randint(10, 100),
                "price": round(random.uniform(50, 300), 2),
                "pnl": round(random.uniform(-500, 1000), 2)
            })
        
        # Calculate metrics
        final_value = equity_curve[-1]["value"]
        total_return = ((final_value - start_value) / start_value) * 100
        sharpe_ratio = round(random.uniform(0.5, 2.0), 2)
        max_drawdown = round(random.uniform(-0.15, -0.05), 3)
        win_rate = round(random.uniform(0.4, 0.8), 2)
        
        return BacktestResult(
            final_value=round(final_value, 2),
            total_return=round(total_return, 2),
            sharpe_ratio=sharpe_ratio,
            max_drawdown=max_drawdown,
            win_rate=win_rate,
            total_trades=len(trades),
            equity_curve=equity_curve,
            trades=trades
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Backtest failed: {str(e)}")

@router.get("/symbols")
async def get_available_symbols():
    """
    Get list of available symbols for backtesting
    """
    return {
        "symbols": [
            {"symbol": "AAPL", "name": "Apple Inc."},
            {"symbol": "GOOGL", "name": "Alphabet Inc."},
            {"symbol": "MSFT", "name": "Microsoft Corporation"},
            {"symbol": "TSLA", "name": "Tesla Inc."},
            {"symbol": "AMZN", "name": "Amazon.com Inc."},
            {"symbol": "META", "name": "Meta Platforms Inc."},
            {"symbol": "NVDA", "name": "NVIDIA Corporation"},
            {"symbol": "NFLX", "name": "Netflix Inc."},
        ]
    }
