# Trinity Tool Contract v1.0

Status: frozen public ABI

This document defines the stable interoperability boundary for tools that want
to participate in Trinity-style evidence-driven workflows.

The contract is intentionally small. It defines how a tool is invoked, how it
reports outcomes, how it declares artifacts, and how downstream verifiers can
decide whether work may be promoted.

---

## 1. Scope

In scope:

- CLI entrypoint behavior
- input envelope
- output envelope
- exit codes
- verdicts
- artifacts
- errors
- retries
- idempotency
- audit requirements
- security boundary

Out of scope:

- internal tool architecture
- implementation language
- database choice
- UI design
- model or agent behavior
- workflow graph logic

---

## 2. Execution Model

A compatible tool must support a non-interactive shell invocation:

```bash
tool-name --input request.json > response.json
```

The tool may support additional modes, but this mode is the portability
baseline.

Stream discipline:

| Stream | Purpose |
|---|---|
| stdin | Optional input payload or batch content |
| stdout | Machine-readable output envelope only |
| stderr | Human-readable diagnostics |

stdout must not contain banners, progress text, debug logs, or prose outside
the output envelope.

---

## 3. Input Envelope

Input envelope fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `contract_version` | yes | string | Must be `1.0` for this contract |
| `tool` | yes | string | Tool name, e.g. `browser-cli` |
| `tool_version` | recommended | string | Tool implementation version |
| `run_id` | yes | string | Caller-provided correlation id |
| `action` | yes | string | Namespaced action, e.g. `browser.screenshot` |
| `input` | yes | object | Tool-specific request body |
| `constraints` | yes | object | Policy, network, and write boundaries |
| `artifacts` | recommended | object | Artifact destination hints |
| `audit` | recommended | object | Audit destination hints |
| `meta` | optional | object | Caller metadata |

Action namespace format:

```text
<namespace>.<verb>
```

Examples:

- `browser.screenshot`
- `memory.index`
- `verify.pytest`
- `retro.write`

---

## 4. Constraints

The `constraints` object declares what the caller allows.

Required fields:

| Field | Type | Meaning |
|---|---|---|
| `policy_tier` | string | `safe`, `normal`, or `aggressive` |
| `network` | boolean | Whether external network is allowed |
| `write_paths` | array | Paths the tool may write |
| `timeout_ms` | number | Maximum runtime |

Policy tiers:

| Tier | Meaning |
|---|---|
| `safe` | Read-only or local inspection |
| `normal` | Non-destructive writes within declared paths |
| `aggressive` | Destructive, external, or high-risk actions |

Tools must reject actions that exceed the declared tier or write boundary.

---

## 5. Output Envelope

Output envelope fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `contract_version` | yes | string | `1.0` |
| `tool` | yes | string | Tool name |
| `tool_version` | recommended | string | Tool version |
| `run_id` | yes | string | Same run id from input |
| `action` | yes | string | Same namespaced action |
| `status` | yes | string | `PASS`, `FAIL`, or `ERROR` |
| `verdict` | yes | object | Machine-readable result |
| `artifacts` | yes | array | Declared artifacts |
| `logs` | recommended | array | Declared logs |
| `errors` | yes | array | Structured errors |
| `retry` | yes | object | Retry safety information |
| `audit` | recommended | object | Audit event summary |
| `meta` | yes | object | Runtime metadata |

The output envelope must be valid JSON.

---

## 6. Verdict Schema

Verdict fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `code` | yes | string | Stable machine code |
| `summary` | yes | string | Human-readable summary |
| `promotion_allowed` | yes | boolean | Whether this result may advance |
| `evidence_complete` | yes | boolean | Whether required evidence exists |
| `decided_by` | yes | string | `tool`, `verifier`, `policy`, or `human` |

`promotion_allowed=true` is meaningful only when evidence is complete and the
caller trusts the decision layer that produced the verdict.

---

## 7. Artifact Declaration

Every created artifact must be declared.

Artifact fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `type` | yes | string | `file`, `directory`, `url`, or `reference` |
| `path` | yes for files | string | Relative artifact path |
| `sha256` | yes for files | string | Content hash |
| `size_bytes` | recommended | number | File size |
| `mime` | recommended | string | Media type |
| `role` | recommended | string | `evidence`, `log`, `screenshot`, `report`, etc. |
| `metadata` | optional | object | Tool-specific details |

No artifact means no artifact-based trust.

---

## 8. Error Taxonomy

Error fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `code` | yes | string | Upper snake case |
| `message` | yes | string | Human-readable message |
| `recoverable` | yes | boolean | Whether retry may help |
| `category` | yes | string | Category below |
| `details` | optional | object | Structured details |

Standard categories:

- `INVALID_INPUT`
- `POLICY_VIOLATION`
- `PERMISSION_DENIED`
- `TIMEOUT`
- `DEPENDENCY_FAILURE`
- `ARTIFACT_FAILURE`
- `INTERNAL_ERROR`

---

## 9. Exit Codes

| Code | Meaning |
|---:|---|
| 0 | Output envelope status is `PASS` |
| 1 | Output envelope status is `FAIL` |
| 2 | Invalid invocation or malformed input |
| 3 | Policy violation |
| 4 | Configuration error |
| 5 | Permission denied |
| 10 | Timeout |
| 20 | External dependency failure |
| 64-78 | Reserved for sysexits-compatible use |
| 100+ | Tool-specific |

Even on non-zero exit, tools should write an output envelope when possible.

---

## 10. Retry Semantics

Retry fields:

| Field | Required | Type | Meaning |
|---|---:|---|---|
| `safe` | yes | boolean | Whether retry can be attempted safely |
| `reason` | yes | string | Why retry is or is not safe |
| `after_ms` | optional | number | Suggested delay |
| `max_attempts` | optional | number | Suggested maximum |

Destructive actions should default to `retry.safe=false` unless explicitly
idempotent.

---

## 11. Idempotency

Tools should expose idempotency when possible.

If the same `run_id` and action are replayed, the tool should either:

- return the same result,
- detect the prior artifact and return its hash,
- or fail with a structured `IDEMPOTENCY_CONFLICT` error.

---

## 12. Audit Requirements

When an audit log path is provided, tools should emit append-only NDJSON.

Standard event names:

- `tool.run_started`
- `tool.policy_checked`
- `tool.artifact_created`
- `tool.run_completed`
- `tool.run_failed`

Audit events should include:

- timestamp
- tool
- run_id
- action
- status
- artifact hashes when relevant

---

## 13. Security Boundary

Tools must not write outside declared `constraints.write_paths`.

Tools must not use network when `constraints.network=false`.

Tools must not silently upgrade policy tier.

Tools must not place secrets in stdout, artifacts, or audit logs.

Tools should redact credentials in stderr diagnostics.

---

## 14. MCP Bridge Rule

MCP is allowed as an adapter, not as the contract boundary.

If a capability is MCP-only, the adapter must still emit Tool Contract v1.0
input and output envelopes so the audit boundary remains replayable.

