# SOLID — примеры на Python

Учебный проект по дисциплине «Проектирование систем: архитектурные подходы».

Репозиторий содержит небольшие демонстрации каждого принципа SOLID с комментариями в коде:

| Буква | Принцип | Файл | Предметная область |
|-------|---------|------|--------------------|
| **S** | Single Responsibility | `solid_examples/srp.py` | Выдача книг в библиотеке |
| **O** | Open/Closed | `solid_examples/ocp.py` | Экспорт отчётов в разные форматы |
| **L** | Liskov Substitution | `solid_examples/lsp.py` | Подписки с разным биллингом |
| **I** | Interface Segregation | `solid_examples/isp.py` | Офисная техника (печать/скан/факс) |
| **D** | Dependency Inversion | `solid_examples/dip.py` | Сохранение заказов в хранилище |

## Структура

```
solid_examples/
  srp.py
  ocp.py
  lsp.py
  isp.py
  dip.py
main.py
```

## Запуск

```bash
python main.py
```

Каждый модуль можно также запустить отдельно:

```bash
python -m solid_examples.srp
```
