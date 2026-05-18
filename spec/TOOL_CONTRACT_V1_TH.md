# Trinity Tool Contract v1.0 (ไทย)

สถานะ: frozen public ABI

เอกสารนี้นิยาม boundary กลางสำหรับ CLI tools ที่ต้องการทำงานร่วมกับ
Trinity-style evidence-driven workflow

หลักการคือ tool ต้องไม่ส่งแค่ข้อความว่า "สำเร็จ" แต่ต้องส่ง envelope,
verdict, artifact, hash และ audit surface ที่ตรวจซ้ำได้

---

## สิ่งที่ v1.0 freeze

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

---

## รูปแบบการรันขั้นต่ำ

tool ที่ compatible ต้องรันแบบ non-interactive ได้:

```bash
tool-name --input request.json > response.json
```

stdout ต้องเป็น machine-readable JSON เท่านั้น

ข้อความสำหรับคนอ่าน เช่น progress/debug/diagnostic ให้ไปที่ stderr

---

## Input Envelope

field หลัก:

| Field | Required | ความหมาย |
|---|---:|---|
| `contract_version` | yes | `1.0` |
| `tool` | yes | ชื่อ tool |
| `run_id` | yes | correlation id |
| `action` | yes | namespaced action เช่น `browser.screenshot` |
| `input` | yes | request body ของ tool |
| `constraints` | yes | policy, network, write boundary |
| `artifacts` | recommended | artifact destination hint |
| `audit` | recommended | audit destination hint |

---

## Output Envelope

field หลัก:

| Field | Required | ความหมาย |
|---|---:|---|
| `contract_version` | yes | `1.0` |
| `tool` | yes | ชื่อ tool |
| `run_id` | yes | correlation id |
| `action` | yes | action เดียวกับ input |
| `status` | yes | `PASS`, `FAIL`, `ERROR` |
| `verdict` | yes | machine-readable result |
| `artifacts` | yes | artifact ที่สร้าง |
| `errors` | yes | structured errors |
| `retry` | yes | retry safety |
| `meta` | yes | runtime metadata |

---

## หลักการสำคัญ

```text
No artifact = no trust.
No verification = no completion.
No authority = no transition.
```

tool ไม่ควรเป็น authority สุดท้ายของงานเสี่ยง แต่ควรส่งหลักฐานให้ verifier,
policy หรือ human gate ตัดสินต่อ

---

## MCP Bridge

MCP ใช้ได้ในฐานะ adapter แต่ไม่ใช่ contract boundary

ถ้า capability อยู่ใน MCP เท่านั้น adapter ต้องแปลงผลให้เป็น Tool Contract
v1.0 envelope ก่อนเข้า audit chain

