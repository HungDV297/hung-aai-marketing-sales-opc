# KẾ HOẠCH THỰC HIỆN GĐ5

> Dựa trên: XayDungPhongMarketingSalse_OPC_GD5.md (1068 dòng)
> Ngày: 2026-06-18
> Owner: LinhAn

---

## TỔNG QUAN

GĐ5 xây lớp nền tảng: Identity + Knowledge + Tool + Permission cho 5 Agent.

**3 trụ cột:**
1. 📚 **Knowledge Foundation** — Audit → Chuẩn hóa → Canonical KB → Agent Packages
2. 🔧 **Tool Connection** — EspoCRM staging + MCP Minimal + Tool Registry
3. 👤 **Development Profiles** — Tạo Hermes profile + gán Skill/Knowledge/Tool

---

## VIỆC CẦN LÀM TRƯỚC KHI BẮT ĐẦU

### ⚠️ Sai lệch Skill NguyenNga

Báo cáo GĐ4 ghi "7 MUST skills" nhưng Skill Map chỉ có 4:
1. customer-health-scoring
2. customer-onboarding
3. retention
4. hormozi-customer-ascension

**Hành động:** Đối chiếu Role Spec → Skill Registry → 27 skill thực tế → xác định thiếu hay đếm sai.

---

## PHÂN PHA THỰC HIỆN

### Phase 5.1 — Knowledge Foundation (~15 tasks)

| Task | Mô tả | Owner |
|------|-------|-------|
| GD05-001 | Audit Knowledge Sources hiện có | LinhAn |
| GD05-002 | Tạo KNOWLEDGE_MASTER_REGISTRY.yaml | LinhAn |
| GD05-003 | Chuẩn hóa Brand Knowledge | LinhAn |
| GD05-004 | Chuẩn hóa Owner Profile (Hùng AAI) | LinhAn |
| GD05-005 | Chuẩn hóa Product Catalog (10 sản phẩm) | LinhAn |
| GD05-006 | Khóa Approved Pricing | LinhAn |
| GD05-007 | Chuẩn hóa Customer Personas (4 B2C + 1 B2B) | LinhAn |
| GD05-008 | Chuẩn hóa Customer Journey | LinhAn |
| GD05-009 | Audit Case Studies | LinhAn |
| GD05-010 | Xây Compliance Knowledge | LinhAn |
| GD05-011 | Xây FAQ Database (50+ câu) | LinhAn |
| GD05-012 | Xây Glossary | LinhAn |
| GD05-013 | Tạo Knowledge Version Policy | LinhAn |
| GD05-014 | Tạo Knowledge Package AlexHormozi | LinhAn |
| GD05-015 | Tạo Knowledge Package ThaoTran | LinhAn |
| GD05-016 | Tạo Knowledge Package NguyenPhuoc | LinhAn |
| GD05-017 | Tạo Knowledge Package VyVy | LinhAn |
| GD05-018 | Tạo Knowledge Package NguyenNga | LinhAn |

### Phase 5.2 — Tool Connection (~7 tasks)

| Task | Mô tả | Owner |
|------|-------|-------|
| GD05-019 | Tạo TOOL_MASTER_REGISTRY.yaml | LinhAn |
| GD05-020 | Tạo TOOL_PERMISSION_MATRIX.md | LinhAn |
| GD05-021 | Tạo EspoCRM Staging | **NguyenLinh** |
| GD05-022 | Build EspoCRM MCP Minimal | **NguyenLinh** |
| GD05-023 | Security Audit MCP | **NguyenLinh** |
| GD05-024 | MCP Functional Test | **NguyenLinh** |
| GD05-025 | Tạo Workspace Policy cho từng Agent | LinhAn |

### Phase 5.3 — Development Profiles (~10 tasks)

| Task | Mô tả | Owner |
|------|-------|-------|
| GD05-026 | Tạo Profile AlexHormozi (Development) | LinhAn |
| GD05-027 | Tạo Profile ThaoTran | LinhAn |
| GD05-028 | Tạo Profile NguyenPhuoc | LinhAn |
| GD05-029 | Tạo Profile VyVy | LinhAn |
| GD05-030 | Tạo Profile NguyenNga | LinhAn |
| GD05-031 | Gán Skill cho 5 Agent | LinhAn |
| GD05-032 | Gán Knowledge cho 5 Agent | LinhAn |
| GD05-033 | Gán Tool cho 5 Agent | LinhAn |
| GD05-034 | Thiết lập Memory Policy | LinhAn |

### Phase 5.4 — Smoke Test & Acceptance (~6 tasks)

| Task | Mô tả | Owner |
|------|-------|-------|
| GD05-035 | Knowledge Retrieval Test | LinhAn |
| GD05-036 | Skill Loading Test | LinhAn |
| GD05-037 | Permission Test | LinhAn |
| GD05-038 | CRM Smoke Test (dữ liệu giả) | LinhAn+NguyenLinh |
| GD05-039 | Escalation Test | LinhAn |
| GD05-040 | GĐ5 Acceptance Report | LinhAn |

---

## DELIVERABLES (55+ files)

```
GD5/
├── knowledge/
│   ├── registry/        (4 files)
│   ├── canonical/       (10 folders: brand, owner, products, personas...)
│   ├── agent-packages/  (5 agent folders)
│   └── evaluations/     (4 test folders)
├── tools/
│   ├── registry/        (3 files)
│   ├── espocrm-mcp-minimal/ (7 files)
│   └── workspaces/      (3 policy files)
├── agents/              (5 agent × 5 files = 25 files)
└── reports/             (5 files)
```

---

## NGUYÊN TẮC GĐ5

| Được làm | Không được làm |
|----------|---------------|
| ✅ Audit + chuẩn hóa knowledge | ❌ Dùng dữ liệu khách thật |
| ✅ Build EspoCRM MCP Minimal | ❌ Dùng zaphod-black/EspoMCP |
| ✅ Tạo Hermes Dev profiles | ❌ Gửi email/tin nhắn thật |
| ✅ Gán Skill/Knowledge/Tool | ❌ Đăng nội dung thật |
| ✅ Smoke test dữ liệu giả | ❌ Chạy campaign thật |
| ✅ Kiểm tra log + permission | ❌ Cấp quyền production |

---

## PHÂN CÔNG

| Vai trò | Trách nhiệm |
|---------|------------|
| **LinhAn** | Knowledge governance, Brand, Products, Personas, FAQ, Profiles, Skill/Knowledge/Tool assignment, Smoke test |
| **NguyenLinh** | EspoCRM staging, MCP build, Security audit, Tool test |
| **Hùng AAI** | Phê duyệt Brand Knowledge, Approved Pricing, Compliance, Acceptance |

---

*GD5_PLAN v1.0 — LinhAn 2026-06-18*
