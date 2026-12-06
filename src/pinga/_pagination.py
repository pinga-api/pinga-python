from __future__ import annotations

from typing import Any, AsyncIterator, Awaitable, Callable, Generic, Iterator, Optional, TypeVar

T = TypeVar("T")

FetchPage = Callable[[Optional[str]], Any]


def _cursor_of(response: dict[str, Any]) -> Optional[str]:
    cursor = response.get("next_cursor")
    return cursor if isinstance(cursor, str) and cursor else None


class _PageBase(Generic[T]):
    def __init__(self, response: dict[str, Any]) -> None:
        self.data: list[T] = list(response.get("data") or [])
        self.has_more: bool = bool(response.get("has_more"))
        #: Cursor opaco da próxima página. Guarde e reenvie como está.
        self.next_cursor: Optional[str] = _cursor_of(response)

    def has_next_page(self) -> bool:
        """Há próxima página. Exige ``has_more`` e um cursor: sem cursor, a iteração para."""
        return self.has_more and self.next_cursor is not None

    def __repr__(self) -> str:
        return f"{type(self).__name__}(items={len(self.data)}, has_more={self.has_more})"


class SyncPage(_PageBase[T]):
    """Uma página de resultados. Iterar percorre os itens desta página e das seguintes."""

    def __init__(self, response: dict[str, Any], fetch_page: Callable[[Optional[str]], dict[str, Any]]) -> None:
        super().__init__(response)
        self._fetch_page = fetch_page

    def next_page(self) -> "SyncPage[T]":
        if not self.has_next_page():
            raise RuntimeError("Não há próxima página: confira has_next_page() antes.")
        return SyncPage(self._fetch_page(self.next_cursor), self._fetch_page)

    def iter_pages(self) -> Iterator["SyncPage[T]"]:
        page: SyncPage[T] = self
        while True:
            yield page
            if not page.has_next_page():
                return
            page = page.next_page()

    def __iter__(self) -> Iterator[T]:
        for page in self.iter_pages():
            yield from page.data


class AsyncPage(_PageBase[T]):
    """Uma página de resultados. ``async for`` percorre os itens desta página e das seguintes."""

    def __init__(
        self, response: dict[str, Any], fetch_page: Callable[[Optional[str]], Awaitable[dict[str, Any]]]
    ) -> None:
        super().__init__(response)
        self._fetch_page = fetch_page

    async def next_page(self) -> "AsyncPage[T]":
        if not self.has_next_page():
            raise RuntimeError("Não há próxima página: confira has_next_page() antes.")
        return AsyncPage(await self._fetch_page(self.next_cursor), self._fetch_page)

    async def iter_pages(self) -> AsyncIterator["AsyncPage[T]"]:
        page: AsyncPage[T] = self
        while True:
            yield page
            if not page.has_next_page():
                return
            page = await page.next_page()

    async def __aiter__(self) -> AsyncIterator[T]:
        async for page in self.iter_pages():
            for item in page.data:
                yield item


class AsyncPager(Generic[T]):
    """Resultado de um ``list(...)`` assíncrono.

    Com ``await``, devolve a primeira página; com ``async for``, percorre todos os itens, buscando
    as páginas seguintes sob demanda.
    """

    def __init__(self, fetch_page: Callable[[Optional[str]], Awaitable[dict[str, Any]]], first_cursor: Optional[str]) -> None:
        self._fetch_page = fetch_page
        self._first_cursor = first_cursor
        self._page: Optional[AsyncPage[T]] = None

    async def _load(self) -> AsyncPage[T]:
        if self._page is None:
            self._page = AsyncPage(await self._fetch_page(self._first_cursor), self._fetch_page)
        return self._page

    def __await__(self) -> Any:
        return self._load().__await__()

    async def __aiter__(self) -> AsyncIterator[T]:
        page = await self._load()
        async for item in page:
            yield item
