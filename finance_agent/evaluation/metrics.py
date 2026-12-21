"""Детерминированные retrieval-метрики по парам (doc_id, page).

Группа evidence_groups покрыта, если найден хотя бы один источник из неё.
"""

def hit_at_k(
    retrieved_chunks: list[dict],
    evidence_groups: list[list[tuple[str, int]]],
    k: int,
) -> bool:
    """Найден ли в первых K чанках хотя бы один допустимый источник."""
    raise NotImplementedError


def recall_at_k(
    retrieved_chunks: list[dict],
    evidence_groups: list[list[tuple[str, int]]],
    k: int,
) -> float:
    """Доля обязательных групп источников, покрытых первыми K чанками."""
    raise NotImplementedError


def full_evidence_coverage_at_k(
    retrieved_chunks: list[dict],
    evidence_groups: list[list[tuple[str, int]]],
    k: int,
) -> bool:
    """Покрыты ли первыми K чанками все обязательные группы источников."""
    raise NotImplementedError
