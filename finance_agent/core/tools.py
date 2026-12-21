"""Инструменты финансового агента.

TODO: Заполните описания аргументов в Pydantic-схемах, уточните docstrings
инструментов и зарегистрируйте их в LLM. Используйте тот же Retriever,
который используется при оценке retrieval.
"""

from langchain_core.tools import tool
from pydantic import BaseModel, Field

from ..rag.retriever import Retriever


class SearchArgs(BaseModel):
    query: str = Field(description="TODO: опишите поисковый запрос")
    doc_ids: list[str] | None = Field(
        default=None,
        description="TODO: опишите ограничение поиска конкретными документами",
    )

    # При необходимости расширьте схему. Например, chunk_type может
    # ограничивать поиск текстовыми или табличными чанками.


def make_search_tool(retriever: Retriever, top_k: int = 5):
    """Создать инструмент поиска с заданным Retriever и фиксированным top_k."""

    @tool(args_schema=SearchArgs)
    def search(query: str, doc_ids: list[str] | None = None) -> list[dict]:
        """Найти релевантные чанки с текстом, doc_id и номерами страниц PDF."""
        # TODO: Вызовите retriever.retrieve() с query, подходящими фильтрами
        # и top_k, заданным при создании инструмента.
        raise NotImplementedError

    return search


class ReadPagesArgs(BaseModel):
    doc_id: str = Field(description="TODO: опишите идентификатор документа")
    pages: list[int] = Field(description="TODO: опишите номера страниц PDF")


@tool(args_schema=ReadPagesArgs)
def read_pages(doc_id: str, pages: list[int]) -> list[dict]:
    """Получить полное содержимое страниц PDF по doc_id и номерам страниц.

    Идентификатор документа и номера страниц можно взять из метаданных
    чанков, возвращённых инструментом search.
    """
    raise NotImplementedError


class CalculateArgs(BaseModel):
    expression: str = Field(description="TODO: опишите арифметическое выражение")


@tool(args_schema=CalculateArgs)
def calculate(expression: str) -> float:
    """Безопасно выполнить арифметическое вычисление."""
    raise NotImplementedError


@tool
def list_documents() -> list[dict]:
    """Получить список доступных документов и отчётных периодов."""
    raise NotImplementedError
