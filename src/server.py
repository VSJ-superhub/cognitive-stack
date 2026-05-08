import asyncio
import json

from fastmcp import FastMCP

from .router import Router, LAYER_ORDER, KEYWORD_MAP

app = FastMCP("cognitive_stack")
_router = Router()


@app.tool()
async def route(task: str) -> str:
    """
    Route a task to the appropriate cognitive layers and return aggregated results.

    Keyword matching selects which layers fire; results are returned in dependency order
    (Memory → Perception → Reasoning → Decision → Planning → Action → Communication).
    """
    results = await _router.fan_out(task)
    return json.dumps(results, indent=2)


@app.tool()
async def status() -> str:
    """Return the manifest of all available cognitive layers and their trigger keywords."""
    manifest = {
        "layers": LAYER_ORDER,
        "keyword_map": {
            layer: [p.strip(r"\b") for p in patterns]
            for layer, patterns in KEYWORD_MAP.items()
        },
        "status": "all_layers_available",
    }
    return json.dumps(manifest, indent=2)


def main() -> None:
    app.run()


if __name__ == "__main__":
    main()
