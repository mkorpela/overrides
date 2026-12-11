from abc import ABC, abstractmethod
from collections.abc import MutableMapping
from concurrent.futures import Future
from typing import Any, Callable

import typing_extensions

from overrides import override


class MyInterface(ABC):
    @abstractmethod
    def run(self) -> "Future[str]":
        pass


class MyInterface2(ABC):
    @abstractmethod
    def run(self, callback: Callable[[str], None]):
        pass


def test_future_is_fine():
    class FutureWorks(MyInterface):
        @override
        def run(self) -> "Future[str]":
            pass


def test_callable_is_fine():
    class CallableWorks(MyInterface2):
        @override
        def run(self, callback: Callable[[str], None]):
            pass


def test_overriding_untyped_from_other_package_is_fine():
    class Params(MutableMapping):
        DEFAULT = object()

        @override
        def pop(
            self, key: str, default: Any = DEFAULT, keep_as_dict: bool = False
        ) -> Any:
            pass


class MyLiteralInterface(ABC):
    @abstractmethod
    def run(self, choice: typing_extensions.Literal["foo", "bar"]) -> None:
        pass


def test_typing_extensions_literal_is_fine():
    # On Python/typing_extensions combinations where typing_extensions.Literal
    # isn't the same object as typing.Literal (e.g. Python 3.10.0), comparing
    # a typing_extensions.Literal parameter used to crash with
    # AttributeError: 'str' object has no attribute 'origin'.
    class LiteralWorks(MyLiteralInterface):
        @override
        def run(self, choice: typing_extensions.Literal["foo", "bar"]) -> None:
            pass
