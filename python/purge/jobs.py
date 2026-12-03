"""Process-local asynchronous job scheduler."""
from __future__ import annotations

import asyncio
import inspect
import logging
import math
from typing import Any, Callable, Optional, Set

log = logging.getLogger(__name__)


class Job:
    def __init__(self) -> None:
        self._stop = asyncio.Event()
        self._task: Optional[asyncio.Task] = None

    def cancel(self) -> None:
        """Prevent future runs; an active callback is allowed to finish."""
        self._stop.set()


class JobScheduler:
    """Run one-shot or repeating callbacks in the current event loop."""
    def __init__(self) -> None:
        self._jobs: Set[Job] = set()
        self._closed = False

    def schedule(self, callback: Callable[..., Any], *, delay: float = 0,
                 interval: Optional[float] = None) -> Job:
        if self._closed:
            raise RuntimeError('scheduler is shut down')
        if not callable(callback):
            raise TypeError('callback must be callable')
        if not math.isfinite(delay) or delay < 0:
            raise ValueError('delay must be finite and non-negative')
        if interval is not None and (not math.isfinite(interval) or interval <= 0):
            raise ValueError('interval must be finite and positive')
        loop = asyncio.get_running_loop()
        job = Job()
        self._jobs.add(job)
        job._task = loop.create_task(self._run(job, callback, delay, interval))
        job._task.add_done_callback(lambda task: self._jobs.discard(job))
        return job

    async def _run(self, job: Job, callback: Callable[..., Any], delay: float,
                   interval: Optional[float]) -> None:
        while not job._stop.is_set():
            if delay:
                try:
                    await asyncio.wait_for(job._stop.wait(), delay)
                    return
                except asyncio.TimeoutError:
                    pass
            if job._stop.is_set():
                return
            try:
                result = callback()
                if inspect.isawaitable(result):
                    await result
            except Exception:
                log.exception('Scheduled job failed')
            if interval is None:
                return
            delay = interval

    async def shutdown(self, *, wait: bool = True) -> None:
        self._closed = True
        jobs = tuple(self._jobs)
        for job in jobs:
            job.cancel()
            if not wait and job._task is not None:
                job._task.cancel()
        tasks = [job._task for job in jobs if job._task is not None]
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
