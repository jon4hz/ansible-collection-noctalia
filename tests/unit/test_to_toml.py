"""Unit tests for the to_toml filter."""

import tomllib

import pytest
from ansible.errors import AnsibleFilterError

from ansible_collections.jon4hz.noctalia.plugins.filter.to_toml import to_toml


def test_roundtrip() -> None:
    """The output parses back to the input."""
    data = {
        "top": 1,
        "theme": {"mode": "dark", "ratio": 1.5, "quote": 'say "hi"\n', "on": True},
        "bar": {"default": {"position": "top", "widgets": ["clock", "tray"]}},
        "plugins": {
            "enabled": [],
            "source": [
                {"name": "official", "enabled": True, "meta": {"kind": "git"}},
                {"name": "dev", "enabled": False},
            ],
        },
        "plugin_settings": {"noctalia/screen_recorder": {"fps": 60}},
        "mixed": [{"a": 1}, 2],
    }
    assert tomllib.loads(to_toml(data)) == data


def test_rejects_unsupported() -> None:
    """None has no TOML representation."""
    with pytest.raises(AnsibleFilterError):
        to_toml({"a": None})
    with pytest.raises(AnsibleFilterError):
        to_toml(["a"])
