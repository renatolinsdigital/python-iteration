"""Loops that wait: one at a time, at the same time, and with a limit."""

import asyncio
from time import perf_counter


async def get_user(user_id):
    """Simulates a request that takes some time."""
    await asyncio.sleep(0.1)
    if user_id == 13:
        raise LookupError("user 13 not found")
    return f"user-{user_id}"


async def one_at_a_time(ids):
    return [await get_user(user_id) for user_id in ids]


async def at_the_same_time(ids):
    # The results keep the order of the ids
    return await asyncio.gather(*(get_user(user_id) for user_id in ids))


async def with_a_limit(ids, limit):
    """Never runs more than `limit` requests at once."""
    semaphore = asyncio.Semaphore(limit)

    async def get_when_free(user_id):
        async with semaphore:
            return await get_user(user_id)

    return await asyncio.gather(*(get_when_free(user_id) for user_id in ids))


async def get_items():
    """An async generator: hides the paging from the code that uses it."""
    pages = [["a", "b"], ["c"], ["d", "e"]]
    for page in pages:
        await asyncio.sleep(0.05)  # Simulates loading one page
        for item in page:
            yield item


async def show_time(title, work):
    start = perf_counter()
    result = await work
    print(f"{title} ({perf_counter() - start:.1f} s):")
    print(f"  {result}")


async def main():
    ids = [1, 2, 3, 4, 5, 6]

    await show_time("One at a time", one_at_a_time(ids))
    await show_time("At the same time", at_the_same_time(ids))
    await show_time("Two at a time", with_a_limit(ids, limit=2))

    print("When one of them fails:")
    results = await asyncio.gather(
        *(get_user(user_id) for user_id in [1, 13, 2]),
        return_exceptions=True,  # Without this, the first error is raised here
    )
    for result in results:
        if isinstance(result, Exception):
            print(f"  Failed: {result}")
        else:
            print(f"  Loaded: {result}")

    print("async for, with values that arrive over time:")
    async for item in get_items():
        if item == "d":
            break
        print(f"  {item}")

    print("The same in a comprehension:")
    print(f"  {[item.upper() async for item in get_items()]}")


asyncio.run(main())
