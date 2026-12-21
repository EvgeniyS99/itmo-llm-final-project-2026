from pathlib import Path

from .schemas import EvaluationCase


DEFAULT_BENCHMARK_PATH = Path(__file__).resolve().parents[2] / "data" / "benchmark" / "ulta_financebench_60.jsonl"


def load_evaluation_cases(
    path: str | Path = DEFAULT_BENCHMARK_PATH,
) -> list[EvaluationCase]:
    """Загрузить предоставленный JSONL — каждая строка представляет EvaluationCase."""
    raise NotImplementedError
