from langchain_core.language_models import BaseChatModel


def create_model(config) -> BaseChatModel:
    """Инициализировать LLM-клиент на основе конфигурации модели.

    TODO: Определите схему конфигурации и выберите подходящий клиент,
    например ChatOpenAI для OpenAI-совместимого API или ChatOllama.
    Настройте параметры генерации и таймауты. Параметры подключения
    и секреты получайте из конфигурации и переменных окружения.
    """
    raise NotImplementedError
