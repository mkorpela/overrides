import typing

from overrides.typing_utils import LITERAL_TYPES, issubtype


class _OtherLiteralForm:
    """Stands in for a `Literal` special form that is a different object
    from `typing.Literal`, as `typing_extensions.Literal` used to be on
    some Python/typing_extensions version combinations (e.g. Python
    3.10.0). `issubtype` used to only recognize `typing.Literal` by
    identity, so a right-hand side built from such a form fell through to
    generic tuple comparison and crashed with
    AttributeError: 'str' object has no attribute 'origin'.
    """

    def __getitem__(self, params: typing.Any) -> typing.Any:
        if not isinstance(params, tuple):
            params = (params,)
        return typing._GenericAlias(self, params)  # type: ignore[attr-defined]


def test_issubtype_handles_divergent_literal_origin(monkeypatch):
    other_literal = _OtherLiteralForm()
    monkeypatch.setattr(
        "overrides.typing_utils.LITERAL_TYPES", LITERAL_TYPES | {other_literal}
    )

    left = other_literal["foo", "bar"]
    right = typing.Literal["foo", "bar"]

    assert issubtype(left, right) is True
    assert issubtype(typing.Literal["foo"], right) is True
    assert issubtype(typing.Literal["baz"], right) is False
