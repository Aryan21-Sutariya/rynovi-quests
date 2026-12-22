"""Day 3 · The speed run

20 pages, 0.2 seconds each. One by one that's 4 seconds. Together it's about 0.2.
Use fake_web.fetch(url) for every request.

Run `python quest.py 3` after each TODO.
"""
import asyncio  # noqa: F401

from quests.day03 import fake_web


async def fetch_one(url: str) -> tuple[str, int]:
    """TODO 3.1 · Fetch one page with `await fake_web.fetch(url)` and return (url, length of the page)."""
    try:
        resl = await  fake_web.fetch(url)
        length = len(resl)
        return (url, length)
    except Exception as e:
        print(f"Error fetching {url}: {e}")

    raise NotImplementedError


async def fetch_all(urls: list[str]) -> list[tuple[str, int]]:
    """TODO 3.2 · Fetch every url AT THE SAME TIME (hint: asyncio.gather) and return results in the same order."""
    tasks = [fetch_one(url) for url in urls]
    results = await asyncio.gather(*tasks)
    return results



async def fetch_all_limited(urls: list[str], limit: int = 3) -> list[tuple[str, int]]:
    """TODO 3.3 · Same as fetch_all, but never more than `limit` fetches at once (hint: asyncio.Semaphore)."""
    sem = asyncio.Semaphore(limit)
    async def limited_fetch(url):
        async with sem:
            return await fetch_one(url)
    task = [limited_fetch(url) for url in urls]
    results = await asyncio.gather(*task)
    return results


async def fetch_all_safe(urls: list[str], timeout: float = 0.5) -> list[tuple[str, int | None]]:
    """TODO 3.4 · Same as fetch_all, but a page that takes longer than `timeout` seconds
    gives (url, None) instead of making everyone wait (hint: asyncio.wait_for and TimeoutError)."""
    sem = asyncio.Semaphore(3)
    async def limited_fetch(url):
        async with sem:
            try:
                return await asyncio.wait_for(fetch_one(url), timeout=timeout)
            except asyncio.TimeoutError:
                return (url, None)
    task = [limited_fetch(url) for url in urls]
    results = await asyncio.gather(*task)
    return results
