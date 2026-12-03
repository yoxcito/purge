import asyncio
import unittest
from purge import JobScheduler


class JobTests(unittest.TestCase):
    def test_repeating_cancel_and_graceful_shutdown(self):
        async def run():
            scheduler = JobScheduler()
            entered, finish = asyncio.Event(), asyncio.Event()
            calls = []
            async def callback():
                calls.append(1)
                entered.set()
                await finish.wait()
            scheduler.schedule(callback, interval=0.01)
            await asyncio.wait_for(entered.wait(), 1)
            shutdown = asyncio.create_task(scheduler.shutdown())
            await asyncio.sleep(0)
            self.assertFalse(shutdown.done())
            finish.set()
            await asyncio.wait_for(shutdown, 1)
            self.assertEqual(calls, [1])
            with self.assertRaises(RuntimeError):
                scheduler.schedule(callback)
        asyncio.run(run())

    def test_invalid_and_cancelled_jobs(self):
        async def run():
            scheduler = JobScheduler()
            calls = []
            for kwargs in ({'delay': -1}, {'interval': 0}, {'delay': float('nan')}):
                with self.assertRaises(ValueError):
                    scheduler.schedule(lambda: None, **kwargs)
            job = scheduler.schedule(lambda: calls.append(1), delay=1)
            job.cancel()
            await scheduler.shutdown()
            self.assertEqual(calls, [])
        asyncio.run(run())
