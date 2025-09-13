from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from database import User
from utils import hash_password
from typing import Optional

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    result = await db.execute(select(User).filter(User.email == email))
    return result.scalars().first()

async def get_user_by_username(db: AsyncSession, username: str) -> Optional[User]:
    result = await db.execute(select(User).filter(User.username == username))
    return result.scalars().first()

async def get_user(db: AsyncSession, user_id):
    result = await db.execute(select(User).filter(User.id == user_id))
    return result.scalars().first()

async def create_user(db: AsyncSession, email: str, username: str, password: str) -> User:
    hashed_pwd = hash_password(password)
    user = User(email=email, username=username, password_hash=hashed_pwd)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def update_user_display_name(db: AsyncSession, user: User, display_name: str) -> User:
    user.display_name = display_name
    await db.commit()
    await db.refresh(user)
    return user
