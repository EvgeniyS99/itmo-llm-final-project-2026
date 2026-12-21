from .embedder import Embedder


class Ingestor:
    """Подготовка и индексация документов для retrieval."""

    def __init__(self, embedder: Embedder, vector_store):
        self.embedder = embedder
        self.vector_store = vector_store

    def parse(self, path: str) -> list[dict]:
        """Извлечь содержимое PDF с сохранением исходных номеров страниц.

        Самостоятельно определите формат представления страниц и метаданных.
        Используйте идентификаторы документов из каталога data/documents.json.
        """
        raise NotImplementedError

    def chunk(self, document: list[dict]) -> list[dict]:
        """Разбить содержимое документа на чанки для индексации.

        Продумайте стратегию обработки текста и таблиц. Сохраните связь каждого
        чанка с документом и страницей или страницами PDF.
        """
        raise NotImplementedError

    def ingest(self, paths: list[str]) -> list[dict]:
        """Подготовить корпус целиком: парсинг, chunking, embeddings и индексация.

        Вернуть подготовленные чанки. Используйте тот же Embedder и совместимое
        хранилище, что и при поиске.
        """
        raise NotImplementedError
