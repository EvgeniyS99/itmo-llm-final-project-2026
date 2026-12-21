class Embedder:
    def __init__(self, model_name: str):
        self.model_name = model_name
        # TODO: Инициализируйте выбранную embedding-модель или API-клиент.

    def encode_query(self, query: str) -> list[float]:
        """Преобразовать поисковый запрос в embedding."""
        raise NotImplementedError

    def encode_documents(self, texts: list[str]) -> list[list[float]]:
        """Преобразовать тексты чанков в embeddings в порядке входных текстов.

        Учтите особенности выбранной модели, например префиксы для документов
        и запросов. При необходимости реализуйте батчинг.
        """
        raise NotImplementedError
