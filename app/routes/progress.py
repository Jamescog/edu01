from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List
from app.database import get_db
from app.models.progress import Progress
from app.models.user import User
from app.schemas.progress import ProgressCreate, ProgressResponse

router = APIRouter(prefix="/progress", tags=["progress"])


@router.post("", response_model=ProgressResponse, status_code=201)
async def create_progress(progress: ProgressCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == progress.user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    new_progress = Progress(
        user_id=progress.user_id,
        lesson=progress.lesson,
        score=progress.score,
        completed=progress.completed,
        time_spent=progress.time_spent
    )
    db.add(new_progress)
    await db.commit()
    await db.refresh(new_progress, ["user"])
    return new_progress


@router.get("", response_model=List[ProgressResponse])
async def get_all_progress(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Progress).options(selectinload(Progress.user))
    )
    progress_records = result.scalars().all()
    return progress_records
