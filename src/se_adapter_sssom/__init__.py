"""SSSOM adapter for se-mapspec.

Connects the Simple Standard for Sharing Ontological Mappings (SSSOM)
to the MapSpec interfaces, using sssom-py for parsing.

USAGE
    uv run se-mapspec capabilities
    uv run se-mapspec inspect examples/inspection.toml

REQ: se-mapspec finds this adapter through the entry point declared
     in pyproject.toml; nothing imports this package by name.
"""

from se_adapter_sssom.adapter import ADAPTER, CONFIG, inspect_sssom

__all__ = ["ADAPTER", "CONFIG", "inspect_sssom"]
