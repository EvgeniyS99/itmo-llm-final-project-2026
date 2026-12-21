from abc import ABC, abstractmethod


class BaseGraph(ABC):
    """Общий интерфейс для разговорных графов LangGraph."""

    def __init__(self, llm, checkpointer):
        self.llm = llm
        self.checkpointer = checkpointer
        self.graph = self.build_graph()

    @abstractmethod
    def build_graph(self):
        """Создать и вернуть скомпилированный граф LangGraph."""
        raise NotImplementedError

    def invoke(self, message: str, thread_id: str) -> dict:
        """Выполнить один ход диалога и вернуть итоговое состояние графа.

        Продумайте, как извлечь финальный ответ, выбранные источники и результаты
        инструментов для API и evaluation.
        """
        raise NotImplementedError

    def stream_events(self, message: str, thread_id: str):
        """Выполнить один ход диалога в потоковом режиме.

        Продумайте обработку обновлений графа и чанков сообщений LLM, а также
        формат событий для интерфейса.
        """
        raise NotImplementedError

    @staticmethod
    def create_config(thread_id: str):
        """Сформировать конфигурацию для сохранения состояния диалога."""
        return {"configurable": {"thread_id": thread_id}}

    def get_state(self, thread_id: str):
        """Получить текущее состояние графа для указанного диалога."""
        raise NotImplementedError

    def draw_graph(self):
        """Визуализировать структуру скомпилированного графа."""
        raise NotImplementedError
