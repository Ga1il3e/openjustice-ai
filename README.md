# OpenJustice AI

An early-stage open-source framework for source-grounded legal education and verification, initially focused on France.

## Why

Legal AI can produce convincing but unsupported citations. OpenJustice aims to give civic-tech developers, educators and researchers reusable evidence checks and transparent review workflows.

## v0.1.0 — offline evidence checker

This standalone Python prototype checks source IDs, configured official URL hosts and quotation matches against supplied source text. Missing or unmatched evidence blocks the workflow. Successful checks still require human review. It does not retrieve sources, authenticate supplied text, establish that a claim follows from a quote, check current law or provide legal advice. No publication is authorized by the checker.

## Run

Python 3.10+, no runtime dependencies.

```sh
python -m openjustice.cli examples/synthetic.json
python -m unittest discover -s tests -v
```

Optional installation: `pip install .` then `openjustice examples/synthetic.json`.
The example uses deliberately synthetic text, not a real legal citation. The CLI returns 0 for evidence matched (review required), 1 for blocked, and 2 for invalid input.

## Roadmap

- Official-source retrieval with version and provenance tracking.
- Reviewed citation and legal-entailment evaluation dataset.
- Model-independent research and audit interfaces, including optional Claude workflows.
- Human review records and nonprofit/civic-tech pilot feedback.

This is a new clean prototype inspired by a private legal education project; its private agents and assets are not included. No external adoption or legal accuracy benchmark is claimed.

## License

Apache-2.0. Contributions welcome; see CONTRIBUTING.md and SECURITY.md.
