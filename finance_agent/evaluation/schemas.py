from typing import Literal

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    """Эталонный источник из benchmark: документ, страница и фрагмент текста."""

    doc_id: str
    page: int = Field(ge=1)
    kind: str
    excerpt: str
    table_header: str | None = None


class EvaluationCase(BaseModel):
    """Схема одного кейса benchmark из файла ulta_financebench_63.jsonl.

    В этом датасете answer_value задан для вопросов с одним числовым эталоном.
    Для текстовых и комбинированных ответов используется поле answer.
    """

    id: str
    question: str
    answer: str
    category: Literal[
        "text_retrieval", "table_retrieval", "numerical_reasoning", "multi_document", "out_of_scope"
    ]
    source: str
    evidence: list[Evidence]
    evidence_groups: list[list[tuple[str, int]]]
    calculation: dict | None = None
    unit: str | None = None
    answer_value: float | None = None
    absolute_tolerance: float | None = None


class EvaluationOutput(BaseModel):
    """Фактический результат одного запроса в любом режиме evaluation.

    При retrieval заполняются retrieved_chunks, при end-to-end — answer,
    sources и при наличии результаты инструментов. Формат чанков и источников
    согласуйте с контрактами своего Retriever и агента.
    """

    answer: str | None = None
    retrieved_chunks: list[dict] = Field(default_factory=list)
    sources: list[dict] = Field(default_factory=list)
    tool_calls: list[dict] = Field(default_factory=list)
    error: str | None = None


class RetrievalEvaluationResult(BaseModel):
    """Результаты детерминированной оценки поиска по одному вопросу.

    Ключ каждого словаря — K, значение — соответствующая метрика.
    """

    hit_at_k: dict[int, bool]
    recall_at_k: dict[int, float]
    full_evidence_coverage_at_k: dict[int, bool]


class CorrectnessEvaluationResult(BaseModel):
    """Результат проверки правильности ответа агента.

    При использовании LLM-as-Judge также служит схемой structured output модели.
    """

    reason: str
    score: Literal[0.0, 0.5, 1.0]
