from abc import ABC, abstractmethod

from langchain_core.language_models import BaseChatModel

from ..core.base.base_graph import BaseGraph
from ..rag.retriever import Retriever
from .schemas import (
    CorrectnessEvaluationResult,
    EvaluationCase,
    EvaluationOutput,
    RetrievalEvaluationResult,
)


class BaseEvaluator(ABC):
    """Общий интерфейс для разных режимов оценки benchmark."""

    @abstractmethod
    def run(self, question: str) -> EvaluationOutput:
        """Выполнить запрос и получить фактический результат для оценки."""
        raise NotImplementedError

    @abstractmethod
    def evaluate(
        self, case: EvaluationCase, output: EvaluationOutput
    ) -> RetrievalEvaluationResult | CorrectnessEvaluationResult:
        """Сопоставить фактический результат с эталонной разметкой."""
        raise NotImplementedError


class RetrievalEvaluator(BaseEvaluator):
    """Оценка качества поиска по документам."""

    def __init__(self, retriever: Retriever, k_values: list[int]):
        self.retriever = retriever
        self.k_values = k_values

    def run(self, question: str) -> EvaluationOutput:
        """Вызвать Retriever и сохранить ранжированные чанки в EvaluationOutput.

        Для оценки нескольких K можно запросить max(k_values) чанков.
        """
        raise NotImplementedError

    def evaluate(
        self, case: EvaluationCase, output: EvaluationOutput
    ) -> RetrievalEvaluationResult:
        """Рассчитать Hit@K, Recall@K и Full Evidence Coverage@K для вопроса.

        Используйте функции из metrics.py, ранжированные чанки и группы
        эталонных пар (doc_id, page) из evidence_groups.
        """
        raise NotImplementedError


class AnswerEvaluator(BaseEvaluator):
    """End-to-end оценка правильности ответа агента."""

    def __init__(self, agent: BaseGraph, judge_model: BaseChatModel):
        self.agent = agent
        self.judge_model = judge_model

    def run(self, question: str) -> EvaluationOutput:
        """Вызвать FinancialGraph с новым thread_id для каждого вопроса.

        Извлеките итоговый текст ответа и источники из состояния графа.
        Сохраните их в EvaluationOutput.
        """
        raise NotImplementedError

    def evaluate(
        self, case: EvaluationCase, output: EvaluationOutput
    ) -> CorrectnessEvaluationResult:
        """Проверить фактическую правильность и полноту ответа агента.

        Для числовых ответов используйте answer_value, unit и absolute_tolerance.
        Для текстовых ответов разработайте промпт LLM-as-Judge и используйте
        judge_model.with_structured_output(CorrectnessEvaluationResult).
        Для смешанных ответов проверьте числовую и текстовую составляющие.
        Для out_of_scope оцените корректность отказа при отсутствии данных.
        Неуспешные запросы учитывайте при расчёте итоговой метрики.
        """
        raise NotImplementedError
