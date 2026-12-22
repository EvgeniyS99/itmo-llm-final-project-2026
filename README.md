# Financial Research Agent

## Структура

- `finance_agent/core/` — LangGraph, состояние, инструменты и промпты.
- `finance_agent/rag/` — embeddings, ingestion и retrieval.
- `finance_agent/evaluation/` — загрузка benchmark и оценка retrieval и ответов агента.
- `finance_agent/app/` — FastAPI и браузерный чат через HTTP API.
- `data/` — пять PDF Ulta Beauty и каталог документов `documents.json`.
- `data/benchmark/ulta_financebench_63.jsonl` — 60 вопросов по документам и 3 вопроса вне корпуса для evaluation.
- `tests/`, `report/` — тесты и артефакты сдачи.

## Работа над заданием

Создайте свою ветку и выполните все задания в соответствии с [ASSIGNMENT.md](ASSIGNMENT.md).

В качестве архитектурного референса можно использовать проект [MathTutor](https://github.com/EvgeniyS99/math_tutor), который был продемонстрирован ранее на лекции.

## Запуск и демонстрация

- TODO: Добавьте инструкцию по запуску приложения через Docker и запуску evaluation.
- TODO: Приложите демонстрацию работающего приложения.

DUMMY FOR TEST FOR PR