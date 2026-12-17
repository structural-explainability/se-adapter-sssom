"""Tests for the SSSOM adapter: contract, discovery, inspection, and CLI use."""

import json
from pathlib import Path
import shutil

import pytest
from se_mapspec.adapters import discover_adapters
from se_mapspec.cli import main
from se_mapspec.configuration import load_inspection_config
from se_mapspec.testing import check_adapter

from se_adapter_sssom import ADAPTER, CONFIG, inspect_sssom

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
EXAMPLE_TSV = EXAMPLES / "mp_hp_eye_impc.sssom.tsv"
EXAMPLE_SHA256 = "b3bd039ad77952ca346327cc174002faab4f7028bb7e5fa8c67fdf7fa8444f2e"


# === CONTRACT AND DISCOVERY ===


def test_adapter_meets_mapspec_contract() -> None:
    # OBS: sssom-py 0.4.23 rejects this artifact in strict mode;
    #      permissive mode accepts it, so the contract uses both.
    assert check_adapter(ADAPTER, EXAMPLE_TSV) == []


def test_adapter_is_discovered_through_entry_point() -> None:
    discovery = discover_adapters()
    assert "sssom" in discovery.adapters
    installed = discovery.adapters["sssom"]
    assert installed.distribution == "se-adapter-sssom"
    assert installed.adapter is ADAPTER


def test_configuration_is_packaged_and_consistent() -> None:
    assert CONFIG.id == "sssom"
    assert CONFIG.format == "sssom-tsv"
    assert CONFIG.parser_distribution == "sssom"
    assert CONFIG.required_projection["subject_id"] == "source"
    assert CONFIG.optional_projection == {"predicate_modifier": "modifier"}


# === SSSOM INSPECTION ===


def test_permissive_after_strict() -> None:
    result = inspect_sssom(EXAMPLE_TSV, modes=("strict", "permissive"))
    assert result.native.digest == EXAMPLE_SHA256
    assert [a.mode for a in result.parse_attempts] == ["strict", "permissive"]
    assert result.accepted_mode == "permissive"
    assert result.ok
    assert len(result.mappings) == 47
    first = result.mappings[0]
    assert (first.source, first.relation, first.target) == (
        "MP:0001289",
        "skos:closeMatch",
        "HP:0007968",
    )
    assert first.justification == "semapv:LexicalMatching"
    assert first.modifier is None


def test_native_fields_are_all_standard() -> None:
    # OBS: sssom-py 0.4.23 strict mode still rejects this artifact.
    result = inspect_sssom(EXAMPLE_TSV, modes=("strict",))
    assert result.native_metadata_check is not None
    assert result.native_column_check is not None
    assert result.native_metadata_check.nonstandard == ()
    assert result.native_column_check.nonstandard == ()


def test_reports_nonstandard_metadata(tmp_path: Path) -> None:
    path = tmp_path / "bad.sssom.tsv"
    path.write_text(
        "# mapping_set_id: https://example.org/m\n"
        "# made_up_key: 1\n"
        "subject_id\tpredicate_id\tobject_id\tmapping_justification\n"
        "A:1\tskos:exactMatch\tB:1\tsemapv:ManualMappingCuration\n",
        encoding="utf-8",
    )
    result = inspect_sssom(path, modes=("permissive",))
    assert result.native_metadata_check is not None
    assert result.native_metadata_check.nonstandard == ("made_up_key",)


def test_missing_required_column(tmp_path: Path) -> None:
    path = tmp_path / "partial.sssom.tsv"
    path.write_text(
        "# mapping_set_id: https://example.org/m\n"
        "# license: https://creativecommons.org/publicdomain/zero/1.0/\n"
        "subject_id\tpredicate_id\tobject_id\n"
        "A:1\tskos:exactMatch\tB:1\n",
        encoding="utf-8",
    )
    result = inspect_sssom(path, modes=("permissive",))
    # OBS: sssom-py 0.4.23 accepts this and fills in mapping_justification.
    #      The adapter judges required fields by the native columns.
    assert result.accepted_mode == "permissive"
    assert result.missing_required_fields == ("mapping_justification",)
    assert result.mappings == ()
    assert not result.ok


def test_dropped_rows_are_counted(tmp_path: Path) -> None:
    path = tmp_path / "blank.sssom.tsv"
    path.write_text(
        "# mapping_set_id: https://example.org/m\n"
        "subject_id\tpredicate_id\tobject_id\tmapping_justification\n"
        "A:1\tskos:exactMatch\tB:1\tsemapv:ManualMappingCuration\n"
        "A:2\tskos:exactMatch\t\tsemapv:ManualMappingCuration\n",
        encoding="utf-8",
    )
    result = inspect_sssom(path, modes=("permissive",))
    assert result.native_row_count == 2
    assert len(result.mappings) == 1
    assert result.rows_not_viewed == 1
    assert not result.ok
    assert any("object_id" in w for w in result.parse_attempts[-1].warnings)


# === CLI WITH THE INSTALLED ADAPTER ===


def test_example_configs_load() -> None:
    for name in ("inspection.toml", "inspection-strict.toml"):
        config = load_inspection_config(EXAMPLES / name)
        assert config.adapter == "sssom"
        assert config.input_path == EXAMPLE_TSV.resolve()


def test_cli_inspects_example(tmp_path: Path) -> None:
    for name in ("mp_hp_eye_impc.sssom.tsv", "inspection.toml"):
        shutil.copyfile(EXAMPLES / name, tmp_path / name)
    config = tmp_path / "inspection.toml"

    assert main(["inspect", str(config), "--write"]) == 0
    data = json.loads(
        (tmp_path / "output" / "inspection.json").read_text(encoding="utf-8")
    )
    assert data["outcome"] == "accepted"
    assert data["adapter"]["distribution"] == "se-adapter-sssom"
    assert data["native"]["sha256"] == EXAMPLE_SHA256
    assert data["mappings"]["count"] == 47


def test_cli_strict_only_exits_rejected() -> None:
    # OBS: Exit 1 reflects sssom-py 0.4.23 strict-mode behavior.
    assert main(["inspect", str(EXAMPLES / "inspection-strict.toml")]) == 1


def test_capabilities_lists_sssom(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["capabilities"]) == 0
    out = capsys.readouterr().out
    assert "Adapter: sssom" in out
    assert "distribution: se-adapter-sssom" in out
