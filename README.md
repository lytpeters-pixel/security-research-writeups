# Security research and laboratory write-ups

Four reproducible research notes about interpreting web, TLS and API assessment evidence. Each starts with a question, cites measured fixture output and explains what would require further validation.

- [Interpreting browser-header hardening evidence](writeups/http-header-evidence.md)
- [What a verified TLS handshake establishes](writeups/tls-handshake-inference.md)
- [Comparing API authorization denial evidence](writeups/api-denial-evidence.md)
- [What a small rate-limit test establishes](writeups/api-fixed-window-evidence.md)

## Reproduce the comparisons

Use Python 3.9 or newer and run from the repository root. No third-party packages or network connectivity are required.

```sh
python3 -m research_checks
python3 -m unittest discover -s tests -v
```

The controlled input is copied from the corresponding local portfolio labs. `research_checks/__main__.py` recomputes the status counts, handshake summary and denial-response comparisons. Review the [derived output](evidence/summary.json) and [test transcript](evidence/test-run.txt). All 6 tests passed on December 9, 2026 with Python 3.9.6 on macOS.

## Interview preparation

Pick one claim and point to the specific field or assertion supporting it. Explain the gap between the observed result and a stronger claim. Describe what evidence would change the conclusion in an authorized assessment.

## Provenance

AI-assisted notes, comparison code and test execution for Peter Olaitan's portfolio. The source observations were collected from controlled fixtures, including the local TLS handshake. Peter's independent reproduction and review are pending.

## Upgrade verification

The fixed-window article adds an interpretation of API budget and window-boundary evidence. Its rate-limit and reset claims are checked against the original scenario output. The other articles retain their original scope and raw evidence.

```sh
python3 -m research_checks
python3 -m unittest discover -s tests -v
```

```mermaid
flowchart LR
    A[Source lab outputs] --> B[Reproduce comparisons] --> C[Check claims with tests] --> D[Technical articles and evidence]
```

[Current test transcript](evidence/test-run.txt)
