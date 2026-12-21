from langgraph.prebuilt import ToolNode

from ..base.base_graph import BaseGraph
from .state import ChatState


class FinancialGraph(BaseGraph):
    """Финансовый агент.

    Реализуйте ноды графа в виде методов этого класса. Основная нода —
    agent_node. При необходимости добавьте другие ноды. Для выполнения
    инструментов можно использовать ToolNode из LangGraph.
    """

    def __init__(self, llm, tools, checkpointer):
        self.tools = tools
        super().__init__(llm=llm, checkpointer=checkpointer)

    def agent_node(self, state: ChatState):
        """Вызвать LLM с инструментами и обновить состояние графа."""
        raise NotImplementedError

    def build_graph(self):
        """Определить ноды, переходы и скомпилировать граф с checkpointer.

        Продумайте точку входа, условные переходы по tool calls, повторные
        вызовы агента после выполнения инструментов и условия завершения.
        """
        raise NotImplementedError
