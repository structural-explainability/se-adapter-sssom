# SSSOM Adapter

Connects the
[Simple Standard for Sharing Ontological Mappings](https://mapping-commons.github.io/sssom/)
(SSSOM) to
[Structural Explainability MapSpec](https://github.com/structural-explainability/se-mapspec).
Installing se-adapter-sssom makes the `sssom` adapter available
to `se-mapspec` commands.

## Principles

- The native SSSOM artifact is authoritative and is preserved byte for byte.
- Parsing is delegated to sssom-py; the adapter does not reimplement SSSOM.
- Native fields and rows are checked independently of the parser verdict.
- Successful parsing does not establish specification conformance
  or mapping correctness.
- Recorded results are engineering observations,
  not independent empirical confirmation.

## Where Decisions Live

These sources are authoritative; this site does not repeat them.

| Topic                                           | Source                                                                                                                                  |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Scope: what the adapter includes and excludes   | [SE_MANIFEST.toml](https://github.com/structural-explainability/se-adapter-sssom/blob/main/SE_MANIFEST.toml)                            |
| Projection to mapping views; known limitations  | [sssom.toml](https://github.com/structural-explainability/se-adapter-sssom/blob/main/src/se_adapter_sssom/sssom.toml)                   |
| Inspection behavior; observed sssom-py behavior | [adapter.py](https://github.com/structural-explainability/se-adapter-sssom/blob/main/src/se_adapter_sssom/adapter.py) (OBS annotations) |
| Adapter contract                                | [se_mapspec.testing](https://github.com/structural-explainability/se-mapspec/blob/main/src/se_mapspec/testing.py)                       |
| Examples and recorded results                   | [examples](https://github.com/structural-explainability/se-adapter-sssom/blob/main/examples/README.md)                                  |
| Installation and use                            | [README](https://github.com/structural-explainability/se-adapter-sssom/blob/main/README.md)                                             |
| Release procedure                               | [CHANGELOG.md](https://github.com/structural-explainability/se-adapter-sssom/blob/main/CHANGELOG.md)                                    |
| Modules, functions, and parameters              | [API Reference](api.md)                                                                                                                 |

## Primary Sources

- [SSSOM specification](https://mapping-commons.github.io/sssom/)
- [SSSOM repository](https://github.com/mapping-commons/sssom)
- [SSSOM Python implementation (sssom-py)](https://mapping-commons.github.io/sssom-py/)
- [SSSOM research paper](https://doi.org/10.1093/database/baac035)

## History

Development before the adapter moved to this repository is recorded in
[se-mapspec at commit 0dd794a](https://github.com/structural-explainability/se-mapspec/blob/0dd794a/docs/en/interoperability/sssom.md).
