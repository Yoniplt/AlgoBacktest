from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "worker",
    broker=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/0",
    backend=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/0"
)

@celery_app.task(acks_late=True)
def backtest_task(strategy_id: str, start_date: str, end_date: str):
    """
    Dummy backtest task.
    """
    import time
    time.sleep(5) # Simulate work
    return f"Backtest for {strategy_id} from {start_date} to {end_date} completed."
