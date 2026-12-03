from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Generic, Iterable, Iterator, TypeVar

if TYPE_CHECKING:
    from .client import Client


T = TypeVar('T')


class PaginationContext:
    """
    :meta private:
    Contains pagination context data.
    """
    def __init__(
        self,
        instance: Client,
        method: Callable[..., Awaitable[Any]],
        previous_cursor: str | None = None,
        next_cursor: str | None = None,
        **params
    ):
        self.instance = instance
        self.method = method
        self.previous_cursor = previous_cursor
        self.next_cursor = next_cursor
        self.params = params


class PaginatedResult(Generic[T]):
    def __init__(
        self,
        items_iter: Iterable[T],
        context: PaginationContext | None = None
    ):
        self._items_iter = items_iter
        self._context = context

    def set_client(self, instance: Client) -> None:
        if not self._context:
            return
        self._context.instance = instance

    @property
    def previous_cursor(self) -> str | None:
        return self._context and self._context.previous_cursor

    @property
    def next_cursor(self) -> str | None:
        return self._context and self._context.next_cursor

    async def _page(self, cursor: str | None, **kwargs) -> PaginatedResult[T]:
        if not cursor:
            return self._empty()

        context = self._context
        params = {
            **context.params,
            **kwargs,
            'cursor': cursor
        }
        return await context.method(context.instance, **params)

    async def previous(self, **kwargs) -> PaginatedResult[T]:
        """
        Returns the previous page result.
        """
        return await self._page(self.previous_cursor, **kwargs)

    async def next(self, **kwargs) -> PaginatedResult[T]:
        """
        Returns the next page result.
        """
        return await self._page(self.next_cursor, **kwargs)

    @classmethod
    def _empty(cls):
        return cls([])

    def __iter__(self) -> Iterator[T]:
        yield from self._items_iter

    def __repr__(self) -> str:
        if not self._context:
            return '<PaginatedResult>'

        return f'<PaginatedResult [{self._context.method.__name__}]>'
