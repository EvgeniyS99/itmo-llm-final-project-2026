class InterfaceHTTP:
    def __init__(self, api_base_url: str):
        self.api_base_url = api_base_url

    def create_interface(self):
        """Создать браузерный чат, который отправляет запросы через HTTP API."""
        raise NotImplementedError
