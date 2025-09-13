#!/usr/bin/env python3
"""
Test the backtest functionality
"""
import asyncio
import sys
import os

# Add the user_service directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'user_service'))

async def test_backtest():
    try:
        print("Testing backtest functionality...")
        
        from backtest_service import run_backtest, BacktestRequest
        from database import get_db, User
        from crud import create_user
        from utils import hash_password
        
        # Create a test user
        async for db in get_db():
            test_user = await create_user(
                db, 
                email="test@example.com", 
                username="testuser", 
                password="password123"
            )
            print(f"✅ Test user created: {test_user.email}")
            break
        
        # Test backtest
        backtest_request = BacktestRequest(
            strategy_id="test-strategy-123",
            symbol="AAPL",
            start_date="2020-01-01",
            end_date="2023-01-01",
            initial_capital=10000.0
        )
        
        async for db in get_db():
            result = await run_backtest(backtest_request, test_user, db)
            print(f"✅ Backtest completed successfully!")
            print(f"   - Final Value: ${result.final_value:,.2f}")
            print(f"   - Total Return: {result.total_return:.2f}%")
            print(f"   - Sharpe Ratio: {result.sharpe_ratio:.2f}")
            print(f"   - Max Drawdown: {result.max_drawdown:.2%}")
            print(f"   - Win Rate: {result.win_rate:.2f}%")
            print(f"   - Total Trades: {result.total_trades}")
            print(f"   - Equity Curve Points: {len(result.equity_curve)}")
            print(f"   - Trade History: {len(result.trades)}")
            break
        
        print("\n🎉 Backtest test passed! The date issue is fixed.")
        return True
        
    except Exception as e:
        print(f"❌ Backtest test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_backtest())
    sys.exit(0 if success else 1)
