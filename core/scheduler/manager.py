from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from config.setting import env
import functools
import importlib
import logging
from typing import Optional

SCHEDULED_TASKS = []

def scheduled_task(cron_expression: str):
    """
    Decorator to mark functions as scheduled tasks.
    
    Args:
        cron_expression: Cron expression (5 or 6 parts with seconds)
        
    Example:
        @scheduled_task("*/5 * * * *")
        async def my_task():
            print("Running every 5 minutes")
    """
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                await func(*args, **kwargs)
            except Exception:
                raise
        SCHEDULED_TASKS.append({
            'func': func,
            'cron': cron_expression,
            'id': func.__name__
        })
        return func
    return decorator

class SchedulerManager:
    """
    Static, class-based manager for APScheduler.
    Scans routes/cron.py for tasks decorated with @scheduled_task.
    """
    _scheduler: Optional[AsyncIOScheduler] = None

    @classmethod
    def _initialize(cls):
        if cls._scheduler is None:
            aps_logger = logging.getLogger('apscheduler')
            aps_logger.setLevel(logging.WARNING)
            cls._scheduler = AsyncIOScheduler(timezone=env.SCHEDULER_TIMEZONE)

    @classmethod
    def _scan_for_tasks(cls, module_name: str = "routes.cron"):
        try:
            importlib.import_module(module_name)
            for task_info in SCHEDULED_TASKS:
                cls._register_task(task_info)
        except Exception as e:
            raise e

    @classmethod
    def _register_task(cls, task_info: dict):
        func = task_info['func']
        cron = task_info['cron']
        task_id = task_info['id']
        try:
            trigger = cls._parse_cron(cron)
            cls._scheduler.add_job(
                func, trigger, id=task_id, replace_existing=True
            )
        except Exception as e:
            raise e

    @staticmethod
    def _parse_cron(cron_expression: str) -> CronTrigger:
        parts = cron_expression.split()
        if len(parts) == 5:
            return CronTrigger.from_crontab(cron_expression)
        elif len(parts) == 6:
            second, minute, hour, day, month, day_of_week = parts
            return CronTrigger(
                second=second, minute=minute, hour=hour,
                day=day, month=month, day_of_week=day_of_week
            )
        else:
            raise ValueError(f"Invalid cron expression format: '{cron_expression}'")

    @classmethod
    async def init(cls):
        if env.ENABLE_CRONJOB == 1:
            cls._initialize()
            cls._scan_for_tasks()
            if cls._scheduler and not cls._scheduler.running:
                cls._scheduler.start()

    @classmethod
    async def close(cls):
        if env.ENABLE_CRONJOB == 1:
            if cls._scheduler and cls._scheduler.running:
                cls._scheduler.shutdown(wait=True)