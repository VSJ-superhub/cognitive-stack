from ..provider import complete

_SYSTEM = (
    "You are the Planning layer of a cognitive stack. "
    "Given a task, produce a concrete, ordered sequence of steps to accomplish it."
)


async def sequence(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "planning", "status": "ok", "result": result}
