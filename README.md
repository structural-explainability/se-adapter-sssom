# se-adapter-sssom

<!--
REQ: This README is shown on PyPI; use full URLs, never relative links.
REQ: Python and license badges read from PyPI (shields.io pypi/pyversions, pypi/l).
REQ: Badge only workflows with their own triggers; a workflow that runs
     only through workflow_call shows "no status".
-->

[![PyPI](https://img.shields.io/pypi/v/se-adapter-sssom?logo=pypi&label=pypi)](https://pypi.org/project/se-adapter-sssom/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-adapter-sssom/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-adapter-sssom)
[![Python versions](https://img.shields.io/pypi/pyversions/se-adapter-sssom?logo=python)](https://github.com/structural-explainability/se-adapter-sssom/blob/main/pyproject.toml)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-2F80ED)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-purple)](https://zensical.org/)
[![License](https://img.shields.io/pypi/l/se-adapter-sssom?color=yellow)](https://github.com/structural-explainability/se-adapter-sssom/blob/main/LICENSE)

[![CI](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/deploy-zensical.yml)
[![Release](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/release-pypi.yml)
[![Release-Versions](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/release-pypi-versions.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/release-pypi-versions.yml)
[![Links](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-sssom/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/structural-explainability/se-adapter-sssom/security)

> Inspect SSSOM mapping sets, investigate parser behavior,
> and examine mapping assertions while preserving the original artifact.

## SSSOM Adapter

The [Simple Standard for Sharing Ontological Mappings](https://mapping-commons.github.io/sssom/)
(SSSOM) provides a standard representation for sharing mappings
between ontologies and other semantic resources.

This adapter connects SSSOM to
[Structural Explainability MapSpec](https://github.com/structural-explainability/se-mapspec)
using the established
[sssom-py](https://mapping-commons.github.io/sssom-py/)
implementation for parsing.

## Applications

Use this adapter to investigate questions such as:

- Does the SSSOM parser accept the mapping set?
- Which parsing modes succeed or fail?
- What warnings and diagnostics are produced?
- Which native metadata keys and columns are recognized?
- Are all native mapping rows represented after parsing?
- Which fields remain outside the shared MapSpec mapping view?

## Approach

The adapter preserves the original SSSOM artifact byte for byte.

It records parsing attempts and checks native fields and rows
independently of the parser verdict.

Each available mapping view exposes selected information
from the native representation.

| SSSOM field             | MapSpec field |
| ----------------------- | ------------- |
| `subject_id`            | Source        |
| `predicate_id`          | Relation      |
| `object_id`             | Target        |
| `mapping_justification` | Justification |
| `predicate_modifier`    | Modifier      |

Fields outside the shared mapping view and known adapter
limitations are reported.

Parser acceptance, specification conformance, mapping
completeness, and semantic correctness are distinct findings.

## Use

These examples use [uv](https://docs.astral.sh/uv/).
The adapter requires Python 3.14 or later.

From your Python project directory, install the adapter.
It also installs se-mapspec.

```shell
uv add se-adapter-sssom
```

Confirm se-mapspec finds the adapter:

```shell
uv run se-mapspec capabilities
```

## Example

The [examples](https://github.com/structural-explainability/se-adapter-sssom/tree/main/examples)
include an independently developed SSSOM mapping set containing
47 mappings between mouse and human phenotype ontology terms.

### Download the example

Using PowerShell:

```powershell
$base = "https://raw.githubusercontent.com/structural-explainability/se-adapter-sssom/main/examples"

Invoke-WebRequest "$base/mp_hp_eye_impc.sssom.tsv" -OutFile "mp_hp_eye_impc.sssom.tsv"

Invoke-WebRequest "$base/inspection.toml" -OutFile "inspection.toml"
```

### Inspect the mappings

```shell
uv run se-mapspec inspect
```

Inspection is a dry run by default.

Review the parsing attempts, diagnostics, native field checks,
mapping counts, and fields outside the shared mapping view.

### Save the results

```shell
uv run se-mapspec inspect --write
```

The example writes its results to `output/inspection.json`.

The native mapping file remains unchanged.

## Parsing Modes

| Configuration              | Behavior                                            |
| -------------------------- | --------------------------------------------------- |
| `["strict"]`               | Attempt strict parsing only.                        |
| `["permissive"]`           | Attempt permissive parsing only.                    |
| `["strict", "permissive"]` | Attempt permissive parsing if strict parsing fails. |

The adapter records each attempted parsing mode's verdict,
diagnostics, and warnings.

See the [example development record](https://github.com/structural-explainability/se-adapter-sssom/blob/main/examples/README.md)
for observed parser behavior and limitations.

## Structural Explainability

This adapter provides SSSOM-specific inspection capabilities
through the shared MapSpec interface.

[MapSpec](https://github.com/structural-explainability/se-mapspec)
defines the mapping vocabulary, shared interfaces, adapter
contract, and command-line operations.

[IdentityOps](https://github.com/structural-explainability/se-identity-ops)
investigates identity judgments under declared criteria
and supporting evidence.

## Annotations

[.annotations/annotations.md](https://github.com/structural-explainability/se-adapter-sssom/blob/main/.annotations/annotations.md)

## Changelog

[CHANGELOG.md](https://github.com/structural-explainability/se-adapter-sssom/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/structural-explainability/se-adapter-sssom/blob/main/CITATION.cff)

## Contributing

See [CONTRIBUTING.md](https://github.com/structural-explainability/se-adapter-sssom/blob/main/CONTRIBUTING.md)
for development setup, validation, and contribution instructions.

## Documentation

- [Documentation](https://structural-explainability.github.io/se-adapter-sssom/)

## License

[MIT](https://github.com/structural-explainability/se-adapter-sssom/blob/main/LICENSE)

## Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-adapter-sssom/blob/main/SE_MANIFEST.toml)
