from fastapi import FastAPI

from .schemas import ChatRequest, ChatResponse


app = FastAPI(title="Financial Research Agent")


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Принять сообщение, вызвать граф и сформировать ответ API с источниками."""
    # TODO: Если выбран стриминг, адаптируйте маршрут для StreamingResponse
    # и определите формат SSE-событий.
    raise NotImplementedError


@app.get("/health")
def health():
    """Проверить готовность приложения к обработке запросов."""
    raise NotImplementedError


@app.get("/documents")
def list_documents():
    """Вернуть список доступных документов и их метаданные."""
    raise NotImplementedError


@app.get("/documents/{doc_id}/pdf")
def get_document_pdf(doc_id: str):
    """Опционально: вернуть зарегистрированный PDF для просмотра в браузере.

    Пользователь переходит по ссылке на источник из ответа ассистента.
    Используйте doc_id для выбора файла из data/documents.json и FileResponse
    из fastapi.responses для его выдачи. Реализация относится к задачам со звёздочкой.
    """
    raise NotImplementedError
