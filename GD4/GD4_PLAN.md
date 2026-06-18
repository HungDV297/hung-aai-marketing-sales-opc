# GĐ4 — IMPORT, CUSTOMIZE & BUILD SKILL

> Ngày: 2026-06-18
> Dựa trên: GĐ3 Acceptance Report v1.0.1
> Mục tiêu: Tạo 27+ file SKILL.md cho 5 agent, sẵn sàng GĐ5 (nạp Knowledge + Tool)

---

## Quy trình cho mỗi Skill

### BUILD
1. Tạo file `SKILL.md` từ blank, dựa trên audit spec
2. YAML frontmatter: name, description, agent, category, tools, inputs, outputs, version
3. Markdown body: workflow, rules, examples, test cases, escalation
4. Việt hóa toàn bộ
5. Thêm trading compliance nếu liên quan

### CUSTOMIZE
1. Clone/đọc candidate source
2. Việt hóa, thêm compliance
3. Sửa output format cho phù hợp Hermes
4. Tạo file `SKILL.md` với attribution nguồn gốc

---

## Kế hoạch 5 Phase

| Phase | Tên | Skills | Thư mục |
|:-----:|-----|:------:|---------|
| 4.1 | Foundation (Layer 0) | 5 | `skills/foundation/` |
| 4.2 | Core Strategy (Layer 1-2) | 5 | `skills/strategy/` |
| 4.3 | Production (Layer 3) | 4 | `skills/production/` |
| 4.4 | Operations (Layer 4) | 7 | `skills/operations/` |
| 4.5 | Analytics + CS (Layer 5-6) | 6 | `skills/analytics-cs/` |
| **Tổng** | | **27** | |

---

*GD4_PLAN v1.0 — LinhAn 2026-06-18*
