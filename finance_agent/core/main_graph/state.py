from typing import Annotated, TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class ChatState(TypedDict, total=False):
    messages: Annotated[list[BaseMessage], add_messages]
    # TODO: Определите остальные поля состояния, в том числе данные для
    # источников и ограничения числа вызовов инструментов на один запрос.
