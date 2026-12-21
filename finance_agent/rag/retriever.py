from .embedder import Embedder


class Retriever:
    """Поиск релевантных чанков в подготовленном индексе."""

    def __init__(self, embedder: Embedder, vector_store):
        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filters: dict | None = None,
    ) -> list[dict]:
        """Найти до top_k релевантных чанков в порядке убывания релевантности.

        Для dense retrieval получите embedding запроса и выполните поиск в
        индексе. Продумайте фильтрацию по документам и типу чанка. Результаты
        должны содержать текст, идентификатор документа и номер(а) страниц.
        """
        raise NotImplementedError
