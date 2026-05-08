from ..provider import complete

_SYSTEM = (
    "You are the Action layer of a cognitive stack. "
    "Given a task, determine what actions should be triggered or executed, and describe them concisely."
)


async def execute(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "action", "status": "ok", "result": result}
