import re
from typing import Any

from .layers.memory import recall
from .layers.perception import analyze
from .layers.reasoning import infer
from .layers.decision import score
from .layers.planning import sequence
from .layers.action import execute
from .layers.communication import draft

# Canonical processing order — dependencies flow top to bottom.
LAYER_ORDER = ["memory", "perception", "reasoning", "decision", "planning", "action", "communication"]

KEYWORD_MAP: dict[str, list[str]] = {
    "memory":        [r"\bremember\b", r"\brecall\b", r"\bwhat did\b", r"\blast time\b"],
    "perception":    [r"\bwhat is\b", r"\bwhat does\b", r"\bexplain\b", r"\bdescribe\b"],
    "reasoning":     [r"\banalyze\b", r"\binfer\b", r"\bwhy\b", r"\bbecause\b"],
    "decision":      [r"\bshould i\b", r"\bwhich\b", r"\bscore\b", r"\brank\b", r"\bdecide\b"],
    "planning":      [r"\bplan\b", r"\bsteps\b", r"\bsequence\b", r"\bhow to\b"],
    "action":        [r"\brun\b", r"\bexecute\b", r"\btrigger\b", r"\bdo\b"],
    "communication": [r"\bwrite\b", r"\bdraft\b", r"\bsummarize\b", r"\bformat\b"],
}

_LAYER_FUNCS: dict[str, Any] = {
    "memory": recall,
    "perception": analyze,
    "reasoning": infer,
    "decision": score,
    "planning": sequence,
    "action": execute,
    "communication": draft,
}


class Router:
    def match(self, task: str) -> list[str]:
        lowered = task.lower()
        matched = {
            layer
            for layer, patterns in KEYWORD_MAP.items()
            if any(re.search(p, lowered) for p in patterns)
        }
        return [layer for layer in LAYER_ORDER if layer in matched]

    async def fan_out(self, task: str) -> dict[str, Any]:
        matched = self.match(task)
        if not matched:
            return {"error": "no layers matched", "task": task}

        results: dict[str, Any] = {}
        for layer in matched:
            fn = _LAYER_FUNCS[layer]
            results[layer] = await fn(task)
        return results
