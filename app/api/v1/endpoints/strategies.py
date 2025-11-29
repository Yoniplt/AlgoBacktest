from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api import deps
from app.models import strategy as models
from app.models import user as user_models
from app.schemas import strategy as schemas

router = APIRouter()

@router.get("/", response_model=List[schemas.Strategy])
async def read_strategies(
    db: AsyncSession = Depends(deps.get_db),
    current_user: user_models.User = Depends(deps.get_current_user),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve strategies.
    """
    # For now, return only user's strategies
    # TODO: Add logic for public/shared strategies
    query = select(models.Strategy).filter(models.Strategy.user_id == current_user.id).offset(skip).limit(limit)
    result = await db.execute(query)
    strategies = result.scalars().all()
    return strategies

@router.post("/", response_model=schemas.Strategy)
async def create_strategy(
    *,
    db: AsyncSession = Depends(deps.get_db),
    strategy_in: schemas.StrategyCreate,
    current_user: user_models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new strategy.
    """
    strategy = models.Strategy(
        title=strategy_in.title,
        visibility=strategy_in.visibility,
        logic_graph=strategy_in.logic_graph,
        user_id=current_user.id,
    )
    db.add(strategy)
    await db.commit()
    await db.refresh(strategy)
    return strategy
