from dataclasses import dataclass, field
from time import perf_counter


@dataclass
class RouteDecision:
    provider: str
    model: str
    task_type: str


@dataclass
class GenerationContext:
    task_type: str
    prompt: str
    context: str
    route: RouteDecision
    prompt_with_context: str
    cache_key: str
    cached_content: str | None = None
    result_content: str = ""
    quality_score: float = 0.0
    started_at: float = field(default_factory=perf_counter)
    metadata: dict[str, str | float | int] = field(default_factory=dict)


@dataclass
class GenerationResult:
    provider: str
    model: str
    content: str
    cached: bool
    quality_score: float
