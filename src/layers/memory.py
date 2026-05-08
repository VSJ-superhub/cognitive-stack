from ..provider import complete

_SYSTEM = (
    "You are the Memory layer of a cognitive stack. "
    "Given a task, surface relevant prior context, patterns, or knowledge that would help address it."
)


async def recall(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "memory", "status": "ok", "result": result}
