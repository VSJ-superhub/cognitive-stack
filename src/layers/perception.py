from ..provider import complete

_SYSTEM = (
    "You are the Perception layer of a cognitive stack. "
    "Given a task, analyze what it is asking — identify key concepts, entities, and structure."
)


async def analyze(task: str) -> dict:
    result = await complete(f"{_SYSTEM}\n\nTask: {task}")
    return {"layer": "perception", "status": "ok", "result": result}
