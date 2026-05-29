# Лабораторная работа 3 — база данных SQLite

Приложение ведет учет студентов в базе SQLite и поддерживает CRUD-операции.

## Демонстрационный запуск

```bash
python db_app.py --db demo_students.db demo
```

## Основные команды

```bash
python db_app.py add "Иван Петров" "ИС-21" "ivan@example.ru" 4.6
python db_app.py list
python db_app.py search "ИС-21"
python db_app.py update-grade 1 4.8
python db_app.py delete 1
```

## Возможности

- создание таблицы `students`;
- добавление, просмотр, поиск, изменение и удаление записей;
- проверка email, группы, ФИО и среднего балла;
- хранение данных в файле `students.db`.
