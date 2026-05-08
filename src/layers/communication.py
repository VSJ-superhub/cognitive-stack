from ..provider import complete

_SYSTEM = (
    "You are the Communication layer of a cognitive stack. "
    "Given a task, draft a clear, human-readable response, summary, or formatted output."
)


async def draft(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "communication", "status": "ok", "result": result}
