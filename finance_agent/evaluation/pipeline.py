from collections.abc import Iterable

from .evaluator import BaseEvaluator
from .schemas import EvaluationCase


class EvaluationPipeline:
    """Запуск одного режима evaluation на соответствующей части benchmark."""

    def __init__(self, evaluator: BaseEvaluator):
        self.evaluator = evaluator

    def evaluate_case(self, case: EvaluationCase) -> dict:
        """Получить фактический результат через evaluator.run(case.question).

        Передайте его вместе с case в evaluator.evaluate(). Сохраните
        исходный кейс, фактический результат и рассчитанные оценки.
        """
        raise NotImplementedError

    def evaluate_dataset(self, cases: Iterable[EvaluationCase]) -> dict:
        """Оценить все кейсы и сформировать отчёт с агрегированными метриками.

        Сохраните неуспешные запросы и ошибки, чтобы охватить все вопросы соответствующего режима (60 для retrieval, 63 для end-to-end).
        """
        raise NotImplementedError


# Пример запуска после реализации компонентов:
#
# from .dataset import load_evaluation_cases
# from .evaluator import AnswerEvaluator, RetrievalEvaluator
#
# cases = load_evaluation_cases()
#
# 1. Retrieval evaluation: retriever — объект Retriever с готовым индексом.
# retrieval_evaluator = RetrievalEvaluator(retriever=retriever, k_values=[5, 10])
# retrieval_pipeline = EvaluationPipeline(evaluator=retrieval_evaluator)
# retrieval_report = retrieval_pipeline.evaluate_dataset([case for case in cases if case.evidence_groups])
#
# 2. End-to-end evaluation: agent — FinancialGraph, отвечающий на вопросы.
# judge_model — LLM-клиент для проверки ответов; можно использовать ту же модель.
# answer_evaluator = AnswerEvaluator(agent=agent, judge_model=judge_model)
# answer_pipeline = EvaluationPipeline(evaluator=answer_evaluator)
# answer_report = answer_pipeline.evaluate_dataset(cases)
