"""
SRP — Single Responsibility Principle (принцип единственной ответственности).

Каждый класс отвечает только за одну зону изменений.
Оформление выдачи книги разбито на отдельные сервисы.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    """Модель книги в каталоге библиотеки."""

    isbn: str
    title: str
    author: str


@dataclass(frozen=True)
class BorrowRequest:
    """Заявка читателя на выдачу книги."""

    request_id: str
    book_isbn: str
    reader_email: str


class BookCatalog:
    """SRP: только поиск книги по ISBN."""

    def __init__(self, books: list[Book]) -> None:
        self._books = {book.isbn: book for book in books}

    def find_by_isbn(self, isbn: str) -> Book:
        try:
            return self._books[isbn]
        except KeyError as error:
            raise ValueError(f"Книга не найдена: {isbn}") from error


class BookDescriptionService:
    """SRP: только форматирование описания книги."""

    def describe(self, book: Book) -> str:
        return f'"{book.title}" — {book.author} (ISBN: {book.isbn})'


class ReceiptService:
    """SRP: только формирование квитанции о выдаче."""

    def build_receipt(self, request: BorrowRequest) -> str:
        return f"Квитанция №{request.request_id}, ISBN: {request.book_isbn}"


class MailService:
    """SRP: только отправка уведомлений по email."""

    def send(self, email: str, text: str) -> None:
        print(f"[письмо -> {email}] {text}")


class LibraryBorrowService:
    """
    Координирует процесс выдачи, но не выполняет чужую работу —
    делегирует задачи узкоспециализированным классам.
    """

    def __init__(
        self,
        catalog: BookCatalog,
        description: BookDescriptionService,
        receipt: ReceiptService,
        mail: MailService,
    ) -> None:
        self._catalog = catalog
        self._description = description
        self._receipt = receipt
        self._mail = mail

    def issue_book(self, request: BorrowRequest) -> None:
        book = self._catalog.find_by_isbn(request.book_isbn)
        info = self._description.describe(book)
        receipt = self._receipt.build_receipt(request)
        self._mail.send(request.reader_email, f"Выдана книга: {info}. {receipt}")


def demo_srp() -> None:
    catalog = BookCatalog(
        [
            Book(isbn="978-5-17-001", title="Мастер и Маргарита", author="Булгаков"),
            Book(isbn="978-5-17-002", title="Преступление и наказание", author="Достоевский"),
        ]
    )

    service = LibraryBorrowService(
        catalog=catalog,
        description=BookDescriptionService(),
        receipt=ReceiptService(),
        mail=MailService(),
    )

    service.issue_book(
        BorrowRequest(
            request_id="BR-42",
            book_isbn="978-5-17-001",
            reader_email="student@college.ru",
        )
    )
