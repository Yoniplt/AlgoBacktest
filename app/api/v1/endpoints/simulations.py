from typing import Any
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api import deps
from app.models import user as user_models
from app.worker import backtest_task

router = APIRouter()

class BacktestRequest(BaseModel):
    strategy_id: str
    start_date: str
    end_date: str

class BacktestResponse(BaseModel):
    job_id: str
    status: str

@router.post("/backtest", response_model=BacktestResponse)
async def run_backtest(
    *,
    backtest_in: BacktestRequest,
    current_user: user_models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Trigger a backtest simulation.
    """
    # Push job to queue
    # In a real app, we would validate strategy existence and ownership here
    task = backtest_task.delay(backtest_in.strategy_id, backtest_in.start_date, backtest_in.end_date)

    return {
        "job_id": str(task.id),
        "status": "queued"
    }
