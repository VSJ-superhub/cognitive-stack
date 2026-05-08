from ..provider import complete

_SYSTEM = (
    "You are the Reasoning layer of a cognitive stack. "
    "Given a task, infer underlying causes, draw logical conclusions, and explain the why behind the request."
)


async def infer(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "reasoning", "status": "ok", "result": result}
