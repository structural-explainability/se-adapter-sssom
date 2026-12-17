# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

---

## [0.1.0] - 2026-12-17

### Added

- `sssom` adapter for se-mapspec, registered through the
  `se_mapspec.adapters` entry point.
- Inspection of native SSSOM TSV mapping sets with sssom-py in declared
  parsing modes, recording each attempted mode's verdict, diagnostic,
  and warnings.
- Native metadata, column, and row checks against the SSSOM schema,
  independent of the parser verdict.
- Projection of mapping rows into MapSpec mapping views, configured in
  `sssom.toml`, reporting unprojected fields and known limitations.
- Contract tests with `se_mapspec.testing.check_adapter`.
- SSSOM example with inspection configurations.
- Support for Python 3.14 and 3.15, tested by `release-pypi-versions.yml`.
- Documentation, repository scaffolding, and CI.

---

## Notes on versioning and releases

We use **SemVer**:

- **MAJOR** - Breaking changes.
- **MINOR** - Backward-compatible additions.
- **PATCH** - Fixes, documentation, and tooling.

Package versions are derived from Git tags. Tag `vX.Y.Z` to release.

## Release Procedure (Required)

Follow these steps exactly when creating a new release.

### Task 1. Update release metadata (manual edits)

1.1. `pyproject.toml`: Update if deps `se-mapspec` or `sssom` versions change.
1.2. CHANGELOG.md: add section, move unreleased entries, update links
1.3. `CITATION.cff` - update `version` and `date-released`
1.4. `pyproject.toml` - update build system `fallback-version`

Do not manually edit the generated `src/se_adapter_sssom/_version.py`.

### Task 2. Set Up & Validate

Recommended on Windows. Keep tools updated and check Markdown (requires extra tooling).

```shell
git update-git-for-windows
uv self update
uvx pup-clean@latest
uvx pup-clean@latest --delete
npx markdownlint-cli2 --fix

uv lock --upgrade
uv sync --all-extras
uv run pytest
uv run ty check
uv run ruff check .
```

Required. Update GitHub Actions and
pin all action references to specific vx.y.z SHAs.
Then audit the resulting GitHub configuration
for security findings.
Informational/ignored and some suppressed are fine.

```shell
uvx gha-tools@latest autoupdate --pin=all -s specific --write .github/workflows
uvx zizmor@latest .github/
```

Always last. Get situated for release.
If Mac/linux, use `bash sit.sh`.

```shell
./sit.ps1
uvx cffconvert --validate
uvx --with packaging validate-pyproject pyproject.toml
```

```shell
# Check this adapter's CITATION.cff version against its pyproject.toml fallback-version.
uv run se-mapspec check-version

# Verify adapter registration and discovery (expect "Adapter: sssom" and no WARNING).
uv run se-mapspec capabilities

# Verify end-to-end adapter integration (dry run; expect exit 0).
uv run se-mapspec inspect examples/inspection.toml

# Validate the example with the locked sssom-py (silent on success).
uv run sssom validate examples/mp_hp_eye_impc.sssom.tsv

# Remove old build artifacts.
Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue

# Build both distributions.
uv build

# Validate only Python distribution artifacts.
$artifacts = Get-ChildItem dist -File |
    Where-Object { $_.Name -match '\.(whl|tar\.gz)$' } |
    Select-Object -ExpandProperty FullName

uvx twine check @artifacts

# Verify that the wheel contains the adapter configuration and entry point.
uv run python -c "from pathlib import Path; from zipfile import ZipFile; wheels = list(Path('dist').glob('*.whl')); assert len(wheels) == 1, 'Expected exactly one wheel'; z = ZipFile(wheels[0]); names = z.namelist(); assert 'se_adapter_sssom/sssom.toml' in names, 'Packaged configuration missing'; eps = [n for n in names if n.endswith('.dist-info/entry_points.txt')]; assert eps and 'sssom = se_adapter_sssom:ADAPTER' in z.read(eps[0]).decode(), 'Entry point missing'; print('Wheel configuration and entry point verified')"
```

### Task 3. Commit, push, tag

```shell
git add -A
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success:

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

## Only As Needed (delete a tag)

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/structural-explainability/se-adapter-sssom/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/structural-explainability/se-adapter-sssom/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
