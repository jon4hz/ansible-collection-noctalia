# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""Filter to serialize a dictionary to TOML."""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Mapping
from typing import Any

from ansible.errors import AnsibleFilterError


DOCUMENTATION = """
name: to_toml
short_description: Convert a dictionary to a TOML document
version_added: 0.1.0
author: jon4hz (@jon4hz)
description:
  - Serializes a dictionary of strings, numbers, booleans, lists and nested
    dictionaries to TOML.
  - Nested dictionaries become tables, lists of dictionaries become arrays of
    tables.
options:
  _input:
    description: The dictionary to serialize.
    type: dict
    required: true
"""

EXAMPLES = """
- name: Write a TOML file
  ansible.builtin.copy:
    content: "{{ {'theme': {'mode': 'dark'}} | jon4hz.noctalia.to_toml }}"
    dest: /tmp/config.toml
    mode: "0644"
"""

RETURN = """
_value:
  description: The TOML document.
  type: str
"""


def _key(key: Any) -> str:
    """Quote a key unless it is a bare key."""
    key = str(key)
    return key if re.fullmatch(r"[A-Za-z0-9_-]+", key) else json.dumps(key, ensure_ascii=False)


def _value(value: Any) -> str:
    """Render an inline value."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, Mapping):
        return "{ " + ", ".join(f"{_key(k)} = {_value(v)}" for k, v in value.items()) + " }"
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_value(v) for v in value) + "]"
    raise AnsibleFilterError(f"to_toml: unsupported value {value!r} of type {type(value).__name__}")


def _table(data: Mapping[Any, Any], path: list[str], lines: list[str]) -> None:
    """Append the key/value pairs of a table, then its sub-tables, to lines."""
    tables = []
    for key, value in data.items():
        if isinstance(value, Mapping):
            tables.append((key, [value], "[{0}]"))
        elif (
            isinstance(value, (list, tuple))
            and value
            and all(isinstance(v, Mapping) for v in value)
        ):
            tables.append((key, value, "[[{0}]]"))
        else:
            lines.append(f"{_key(key)} = {_value(value)}")
    for key, items, header in tables:
        child = [*path, _key(key)]
        for item in items:
            body: list[str] = []
            _table(item, child, body)
            # a table holding only sub-tables needs no header of its own
            if header == "[[{0}]]" or not body or body[0] != "":
                lines.extend(["", header.format(".".join(child))])
            lines.extend(body)


def to_toml(data: Mapping[Any, Any]) -> str:
    """Serialize a dictionary to a TOML document."""
    if not isinstance(data, Mapping):
        raise AnsibleFilterError("to_toml: input must be a dictionary")
    lines: list[str] = []
    _table(data, [], lines)
    return "\n".join(lines).strip("\n") + "\n"


class FilterModule:
    """TOML filters."""

    def filters(self) -> dict[str, Callable[..., Any]]:
        """Return the filters of this plugin."""
        return {"to_toml": to_toml}
