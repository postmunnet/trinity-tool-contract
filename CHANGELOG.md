# Changelog

## v1.0.2 - 2026-05-19

Added real `browser-cli v0.3.0` contract examples:

- `examples/input.browser.screenshot.json`
- `examples/output.pass.artifact.json`
- `examples/output.fail.policy.json`
- `examples/output.fail.element.json`

These examples validate against the frozen v1.0 schemas with
`scripts/trinity-contract-test.py`.

## v1.0.1 - 2026-05-18

Added executable validation support for the frozen v1.0 ABI:

- `scripts/trinity-contract-test.py`
- GitHub Actions CI
- CI badge in README
- machine-readable conformance checklist YAML

## v1.0.0 - 2026-05-18

First frozen public ABI for Trinity-compatible CLI tools.

Frozen surfaces:

- input envelope
- output envelope
- exit code meaning
- verdict schema
- artifact declaration
- error taxonomy
- retry semantics
- idempotency expectation
- audit log requirements
- security boundary
