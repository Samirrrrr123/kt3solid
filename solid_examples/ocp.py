"""
OCP — Open/Closed Principle (принцип открытости/закрытости).

Класс ReportExporter открыт для расширения (новые форматы),
но закрыт для изменения — его код не трогаем при добавлении JSON/CSV.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ReportWriter(Protocol):
    """Абстракция: любой класс с методом write подходит как экспортёр."""

    def write(self, title: str, body: str) -> None: ...


class HtmlReportWriter:
    """Конкретная реализация — HTML-отчёт."""

    def write(self, title: str, body: str) -> None:
        print(f"[html] <h1>{title}</h1><p>{body}</p>")


class PlainTextReportWriter:
    """Конкретная реализация — текстовый отчёт."""

    def write(self, title: str, body: str) -> None:
        print(f"[text] {title}\n{body}")


class MarkdownReportWriter:
    """Новый формат добавляется без правок в ReportExporter."""

    def write(self, title: str, body: str) -> None:
        print(f"[md] # {title}\n\n{body}")


@dataclass(frozen=True)
class Report:
    title: str
    body: str


class ReportExporter:
    """Зависит от абстракции ReportWriter, а не от конкретного формата."""

    def __init__(self, writer: ReportWriter) -> None:
        self._writer = writer

    def export(self, report: Report) -> None:
        self._writer.write(report.title, report.body)


def demo_ocp() -> None:
    report = Report(title="Итоги семестра", body="Средний балл: 4.5")

    ReportExporter(HtmlReportWriter()).export(report)
    ReportExporter(PlainTextReportWriter()).export(report)
    ReportExporter(MarkdownReportWriter()).export(report)
