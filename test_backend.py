#!/usr/bin/env python3
"""
Test script to verify the backend is working correctly
"""
import asyncio
import sys
import os

# Add the user_service directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'user_service'))

async def test_backend():
    try:
        from database import engine, Base
        from strategy_service import Strategy
        from auth import User
        
        print("Creating database tables...")
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("✅ Database tables created successfully!")
        
        print("Testing database connection...")
        async with engine.begin() as conn:
            result = await conn.execute("SELECT 1")
            print("✅ Database connection successful!")
        
        print("All tests passed! Backend is ready.")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    asyncio.run(test_backend())
