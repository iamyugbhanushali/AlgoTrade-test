from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import or_
from crud import get_user_by_email, get_user_by_username, create_user, get_user, update_user_display_name
from database import User
from schemas import UserCreate, UserRead, UserUpdate, Token
from utils import verify_password, create_access_token
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from database import get_db
from config import settings
import jwt

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
        user_id: str = payload.get("id")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception
    user = await get_user(db, user_id)
    if user is None:
        raise credentials_exception
    return user

@router.post("/register", response_model=Token)
async def register(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    # Basic validation for required fields
    if not user_create.email or not user_create.username or not user_create.password:
        raise HTTPException(status_code=400, detail="Email, username, and password are required.")

    # Email format validation (simple regex)
    import re
    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_regex, user_create.email):
        raise HTTPException(status_code=400, detail="Invalid email format.")

    # Password length check
    if len(user_create.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters.")

    if await get_user_by_email(db, user_create.email):
        raise HTTPException(status_code=409, detail="Email already registered")
    if await get_user_by_username(db, user_create.username):
        raise HTTPException(status_code=409, detail="Username already taken")
    user = await create_user(db, user_create.email, user_create.username, user_create.password)
    access_token = create_access_token(data={"id": str(user.id), "email": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    user = await get_user_by_email(db, form_data.username) or await get_user_by_username(db, form_data.username)
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = create_access_token(data={"id": str(user.id), "email": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/profile", response_model=UserRead)
async def read_profile(current_user=Depends(get_current_user)):
    return current_user

@router.put("/profile", response_model=UserRead)
async def update_profile(user_update: UserUpdate, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    user = await update_user_display_name(db, current_user, user_update.display_name)
    return user
