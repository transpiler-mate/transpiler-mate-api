from __future__ import annotations

import json
from typing import Literal

import pytest
from pydantic import TypeAdapter

from transpiler_mate.api import AuthorRole, Person


@pytest.mark.parametrize("by_alias", [False, True])
@pytest.mark.parametrize("mode", ["python", "json"])
@pytest.mark.parametrize(
    ("names", "expected"),
    [
        ({"name": "Ada Lovelace"}, "Ada Lovelace"),
        ({"given_name": "Ada", "family_name": "Lovelace"}, "Lovelace, Ada"),
    ],
)
def test_full_name_is_available_but_never_serialized(
    names: dict[str, str], expected: str, mode: Literal["python", "json"], by_alias: bool
) -> None:
    person = Person.model_validate({**names, "email": "ada@example.org"})
    assert person.full_name == expected
    assert "full_name" not in person.model_dump(mode=mode, by_alias=by_alias)
    assert "full_name" not in json.loads(person.model_dump_json(by_alias=by_alias))
    assert person.model_dump(include={"full_name"}) == {}

    role = AuthorRole(role_name="Developer", author=person)
    author_key = "https://schema.org/author" if by_alias else "author"
    assert "full_name" not in role.model_dump(mode=mode, by_alias=by_alias)[author_key]
    assert "full_name" not in json.loads(role.model_dump_json(by_alias=by_alias))[author_key]

    adapter = TypeAdapter(list[Person])
    assert "full_name" not in adapter.dump_python([person], mode=mode, by_alias=by_alias)[0]
    assert "full_name" not in json.loads(adapter.dump_json([person], by_alias=by_alias))[0]


def test_full_name_is_not_in_serialization_schema() -> None:
    assert "full_name" not in Person.model_json_schema(mode="serialization")["properties"]
