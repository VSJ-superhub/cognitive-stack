from ..provider import complete

_SYSTEM = (
    "You are the Decision layer of a cognitive stack. "
    "Given a task, score options, rank choices, and recommend a course of action with rationale."
)


async def score(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "decision", "status": "ok", "result": result}
