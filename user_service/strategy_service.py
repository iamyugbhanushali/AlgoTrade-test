from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.future import select

from database import Base, get_db, User   # ✅ shared Base and User
from auth_utils import get_current_user  # ✅ auth dependency

# --- SQLAlchemy Model ---
class Strategy(Base):
    __tablename__ = "strategies"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# --- Pydantic Schemas ---
class StrategyCreate(BaseModel):
    name: str
    description: Optional[str] = None


class StrategyUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class StrategyOut(BaseModel):
    id: str
    user_id: str
    name: str
    description: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# --- Router ---
router = APIRouter()


@router.post("/", response_model=StrategyOut)
async def create_strategy(
    strategy_in: StrategyCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    new_strategy = Strategy(
        user_id=current_user.id,
        name=strategy_in.name,
        description=strategy_in.description,
    )
    db.add(new_strategy)
    await db.commit()
    await db.refresh(new_strategy)
    return new_strategy


@router.get("/", response_model=List[StrategyOut])
async def list_strategies(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    query = select(Strategy).where(Strategy.user_id == current_user.id)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{strategy_id}", response_model=StrategyOut)
async def get_strategy(
    strategy_id: str,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    strategy = await db.get(Strategy, strategy_id)
    if not strategy or strategy.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return strategy


@router.put("/{strategy_id}", response_model=StrategyOut)
async def update_strategy(
    strategy_id: str,
    strategy_in: StrategyUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    strategy = await db.get(Strategy, strategy_id)
    if not strategy or strategy.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Strategy not found")

    if strategy_in.name is not None:
        strategy.name = strategy_in.name
    if strategy_in.description is not None:
        strategy.description = strategy_in.description

    await db.commit()
    await db.refresh(strategy)
    return strategy


@router.delete("/{strategy_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_strategy(
    strategy_id: str,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    strategy = await db.get(Strategy, strategy_id)
    if not strategy or strategy.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Strategy not found")

    await db.delete(strategy)
    await db.commit()
    return None
