"""asyncio schedules cooperating coroutines on an event loop.

Calling async def returns a coroutine; await runs/suspends it.
Tasks schedule coroutines concurrently. Blocking calls block the loop.
Use asyncio.to_thread for suitable blocking I/O, not arbitrary CPU work.
Cancellation is cooperative; use finally to release resources.
"""
import asyncio

async def fetch_simulated(value):
    await asyncio.sleep(0.01)
    return value * 2

async def main():
    assert await fetch_simulated(3) == 6
    results = await asyncio.gather(*(fetch_simulated(i) for i in range(4)))
    assert results == [0, 2, 4, 6]
    events = []
    started = asyncio.Event()

    async def worker():
        try:
            started.set()
            await asyncio.Event().wait()
        finally:
            events.append("cleanup")

    task = asyncio.create_task(worker())
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert events == ["cleanup"]
    assert await asyncio.to_thread(sum, [1, 2, 3]) == 6
    print("Asyncio: checks passed")

if __name__ == "__main__":
    asyncio.run(main())
