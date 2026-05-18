# Conformance Checklist

A tool is Trinity Tool Contract v1.0 compatible when it satisfies every MUST
below.

## Invocation

- [ ] Provides a CLI entrypoint.
- [ ] Supports non-interactive execution with `--input <path>`.
- [ ] Writes the output envelope to stdout.
- [ ] Writes human diagnostics only to stderr.

## Input

- [ ] Accepts `contract_version: "1.0"`.
- [ ] Requires `tool`, `run_id`, `action`, `input`, and `constraints`.
- [ ] Enforces `constraints.policy_tier`.
- [ ] Enforces `constraints.network`.
- [ ] Enforces `constraints.write_paths`.
- [ ] Enforces `constraints.timeout_ms`.

## Output

- [ ] Emits valid JSON.
- [ ] Emits `contract_version: "1.0"`.
- [ ] Echoes `run_id` and `action`.
- [ ] Emits `status` as `PASS`, `FAIL`, or `ERROR`.
- [ ] Emits a structured `verdict`.
- [ ] Emits an `artifacts` array.
- [ ] Emits an `errors` array.
- [ ] Emits `retry.safe` and `retry.reason`.
- [ ] Emits runtime metadata.

## Artifacts

- [ ] Declares every created artifact.
- [ ] Provides `sha256` for file artifacts.
- [ ] Does not write outside declared paths.

## Errors

- [ ] Uses stable error codes.
- [ ] Uses standard error categories when applicable.
- [ ] Marks retry safety explicitly.

## Audit

- [ ] Emits append-only NDJSON when `audit.log_path` is provided.
- [ ] Includes timestamp, tool, run_id, action, and status.
- [ ] Includes artifact hashes when relevant.

## Security

- [ ] Does not silently upgrade policy tier.
- [ ] Does not use network when disallowed.
- [ ] Does not leak secrets into stdout, artifacts, or audit logs.
- [ ] Redacts credentials in stderr diagnostics.

