"""
ISP — Interface Segregation Principle (принцип разделения интерфейса).

Клиенты не должны зависеть от методов, которые им не нужны.
Интерфейсы PrintCapable, ScanCapable и FaxCapable разделены.
"""

from __future__ import annotations

from typing import Protocol


class PrintCapable(Protocol):
    def print_document(self, pages: int) -> None: ...


class ScanCapable(Protocol):
    def scan_document(self, pages: int) -> None: ...


class FaxCapable(Protocol):
    def send_fax(self, pages: int) -> None: ...


class OfficeMultifunction(PrintCapable, ScanCapable, FaxCapable):
    """Полнофункциональное устройство реализует все интерфейсы."""

    def print_document(self, pages: int) -> None:
        print(f"[МФУ] напечатано страниц: {pages}")

    def scan_document(self, pages: int) -> None:
        print(f"[МФУ] отсканировано страниц: {pages}")

    def send_fax(self, pages: int) -> None:
        print(f"[МФУ] отправлено по факсу страниц: {pages}")


class SimplePrinter(PrintCapable):
    """Принтеру не нужны методы сканирования и факса — только печать."""

    def print_document(self, pages: int) -> None:
        print(f"[принтер] напечатано страниц: {pages}")


def print_lecture_notes(device: PrintCapable, pages: int) -> None:
    """Зависит только от PrintCapable — SimplePrinter достаточно."""

    device.print_document(pages)


def digitize_archive(device: ScanCapable, pages: int) -> None:
    """Зависит только от ScanCapable."""

    device.scan_document(pages)


def demo_isp() -> None:
    mfu = OfficeMultifunction()
    printer = SimplePrinter()

    print_lecture_notes(printer, 12)
    digitize_archive(mfu, 30)
    mfu.send_fax(2)
