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


class NumericAnswerEvaluator:
    """Детерминированная оценка числового ответа при заполненном answer_value."""

    def evaluate(
        self, case: EvaluationCase, output: EvaluationOutput
    ) -> CorrectnessEvaluationResult:
        """Извлечь итоговое числовое значение из output.answer и проверить его.

        Для извлечения можно использовать регулярные выражения или structured
        output вспомогательной LLM. Нормализуйте единицы, масштаб и знак.
        Выполните детерминированное сравнение с case.answer_value с учётом
        case.absolute_tolerance. Верните оценку 0 или 1 и её обоснование.
        """
        raise NotImplementedError


class AnswerEvaluator(BaseEvaluator):
    """End-to-end оценка правильности ответа агента."""

    def __init__(self, agent: BaseGraph, judge_model: BaseChatModel):
        self.agent = agent
        self.judge_model = judge_model
        self.numeric_evaluator = NumericAnswerEvaluator()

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

        Для вопросов, ожидающих единственный числовой результат, используйте
        self.numeric_evaluator.evaluate(case, output). В предоставленном benchmark
        такие вопросы определяются по условию case.answer_value is not None.
        Для текстовых ответов разработайте промпт LLM-as-Judge и используйте
        judge_model.with_structured_output(CorrectnessEvaluationResult).
        Для смешанных ответов проверьте все требуемые числовые значения и пояснения
        (для числовых составляющих также можно использовать детерминированную проверку).
        Для out_of_scope оцените корректность отказа при отсутствии данных.
        """
        raise NotImplementedError
