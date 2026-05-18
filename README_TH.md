# Trinity Tool Contract

ภาษา: [English](README.md) | ไทย

![CI](https://github.com/postmunnet/trinity-tool-contract/actions/workflows/ci.yml/badge.svg)

ABI แบบ stable สำหรับ CLI tools ที่ต้องการทำงานร่วมกับ Trinity

Trinity ไม่เชื่อ tool เพราะ tool พูดสวย แต่เชื่อเพราะ tool ส่งหลักฐานในรูป
contract ที่ตรวจได้:

```text
input envelope -> tool execution -> output envelope -> artifacts -> audit
```

repo นี้ freeze public Tool Contract v1.0 สำหรับ tool ที่ต้องการเสียบเข้า
Trinity หรือ workflow ที่ต้องการ evidence-driven execution

---

## v1.0 freeze อะไรบ้าง?

Tool Contract v1.0 freeze boundary สำคัญ 10 อย่าง:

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

version ต่อไปอาจเพิ่ม field ได้ แต่ tool ที่ compatible กับ v1 ต้องรักษา
core surface นี้ไว้

---

## ทำไมต้องมี repo นี้?

AI agent สามารถบอกว่างานเสร็จได้ แต่ tool ต้องพิสูจน์ว่าเกิดอะไรขึ้นจริง

tool ที่ compatible กับ Trinity ต้องส่ง evidence ที่ machine ตรวจได้:

- command ที่ถูก request
- policy tier ที่ใช้
- สิ่งที่ tool ทำ
- artifact ที่ถูกสร้าง
- hash ของ artifact
- result ผ่านหรือไม่ผ่าน
- retry ได้อย่างปลอดภัยไหม
- audit event ที่ถูก emit

---

## อ่านต่อ

- [`spec/TOOL_CONTRACT_V1_TH.md`](spec/TOOL_CONTRACT_V1_TH.md)
- [`spec/TOOL_CONTRACT_V1.md`](spec/TOOL_CONTRACT_V1.md)
- [`docs/CONFORMANCE.md`](docs/CONFORMANCE.md)
- [`docs/conformance.checks.yaml`](docs/conformance.checks.yaml)

validate envelope ด้วย runner:

```bash
python scripts/trinity-contract-test.py --schema input examples/input.browser.screenshot.json
python scripts/trinity-contract-test.py --schema output examples/output.pass.artifact.json
python scripts/trinity-contract-test.py --schema output examples/output.fail.policy.json
python scripts/trinity-contract-test.py --schema output examples/output.fail.element.json
```

ตัวอย่าง output ชุดนี้มาจาก `browser-cli v0.3.0` จริง:

- PASS พร้อม screenshot artifact
- FAIL จาก policy/network constraint
- FAIL จาก selector ที่หาไม่เจอ
