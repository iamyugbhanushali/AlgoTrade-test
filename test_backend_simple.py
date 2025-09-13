#!/usr/bin/env python3
"""
Simple backend test to verify everything works
"""
import asyncio
import sys
import os

# Add the user_service directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'user_service'))

async def test_backend():
    try:
        print("Testing backend components...")
        
        # Test 1: Import database
        from database import engine, Base, User
        print("✅ Database imports successful")
        
        # Test 2: Create tables
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("✅ Database tables created")
        
        # Test 3: Import strategy service
        from strategy_service import Strategy
        print("✅ Strategy service imports successful")
        
        # Test 4: Import auth
        from auth import router as auth_router
        print("✅ Auth service imports successful")
        
        # Test 5: Import backtest
        from backtest_service import router as backtest_router
        print("✅ Backtest service imports successful")
        
        # Test 6: Import main app
        from main import app
        print("✅ Main app imports successful")
        
        print("\n🎉 All imports successful! Backend is ready.")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_backend())
    sys.exit(0 if success else 1)
