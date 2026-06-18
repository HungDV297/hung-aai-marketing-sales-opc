# CẬP NHẬT TIẾN ĐỘ XÂY DỰNG PHÒNG MARKETING-SALES OPC

**Cập nhật:** 18/06/2026  
**Tổng files đã tạo:** ~240 files

---

## Trạng thái các Giai Đoạn

| GĐ | Tên | Trạng thái | Files | Chi tiết |
|:--:|-----|:----------:|:-----:|----------|
| 0 | Audit mục tiêu và tài sản | ✅ HOÀN TẤT | ~08 | Audit sản phẩm, kênh, leads, website |
| 1 | Thiết kế Agent Organization | ✅ HOÀN TẤT | 07 | Sơ đồ tổ chức, 5 vai trò |
| 2 | Tạo Agent Role Specifications | ✅ HOÀN TẤT | 29 | 5 role spec + contracts + reports |
| 3 | Tìm và audit Skill | ✅ HOÀN TẤT | 16 | 62→49 skills, dependency map, registry |
| 4 | Import, sửa và chuẩn hóa Skill | ✅ HOÀN TẤT | 34 | 34 SKILL.md files (~15,800 dòng) |
| 5 | Nạp Knowledge, Tool, Profiles | ✅ HOÀN TẤT | 20 | EspoCRM staging, MCP 17 tools, 5 profiles |
| 6 | Đào tạo và đánh giá Agent | ✅ HOÀN TẤT | 114 | 44 skill certs, 5 role certs, 8 test groups |
| **7** | **Thiết lập CRM, repo, workflow** | **✅ HOÀN TẤT** | **56** | **Staging infra, 10 workflows, monitoring** |
| **8** | **Chạy staging** | **✅ HOÀN TẤT** | **20** | **Campaign staging CAMP-2026-001, 24/24 PASS, load test 149.93ms avg** |
| **9** | **Chạy funnel pilot** | **⬜ CHỜ LÀM** | **—** | **Funnel thật từ lead→sale→onboarding** |
| **10** | **Đo lường, nâng cấp, nhân bản** | **⬜ CHỜ LÀM** | **—** | **KPI dashboard, cải tiến, scale** |

---

## Quy trình làm việc GĐ8 → GĐ10

**Thay đổi nhân sự từ GĐ8 trở đi:**

| Vai trò | Ai làm | Chi tiết |
|---------|--------|----------|
| **Thi công (Dev)** | 🔷 **Codex** | Chạy từng giai đoạn: tạo code, build, deploy, test |
| **Review & Check** | 🟢 **LinhAn** | Sau khi Codex xong → đọc kết quả, kiểm tra lỗi, báo cáo Hùng |
| **Duyệt & Chỉ đạo** | 👑 **Hùng AAI** | Phê duyệt checkpoint, điều chỉnh hướng nếu cần |

**Luồng làm việc cụ thể:**

```
Hùng → "Làm GĐ8" 
  → LinhAn: "Codex làm GĐ8 nhé!" 
    → Codex chạy xong
  → LinhAn: review + kiểm tra
    → OK? → "Anh Hùng duyệt giùm!"
```

---

## Cập nhật trong quá trình làm

### Những điểm thay đổi so với kế hoạch gốc

1. **EspoCRM thay vì zaphod-black/EspoMCP** — chọn EspoCRM AGPL-3.0 vì license rõ ràng
2. **Model change cho AlexHormozi và NguyenNga** — từ Gemini Flash lên Gemma 4 31B IT (do skills <85%)
3. **n8n DEFERRED** — không cài ở GĐ7, chỉ xem xét khi có Integration Gap Report
4. **Không Docker/MariaDB** — staging dùng PHP built-in server + PostgreSQL
5. **Số lượng skills:** GĐ4 tạo 34 skills (không phải 27 như dự kiến ban đầu)
6. **Thêm Remediation R2** — do 2 Agent không đạt ngưỡng 85% ở lần đầu
7. **GĐ8→10 đổi vai trò** — Codex thi công, LinhAn review, Hùng duyệt (từ 18/06)

### Những điểm giữ nguyên

- ✅ 5 Agent lõi (GrowthStrategist, ContentOps, CRMRevOps, SalesOps, CustomerSuccess)
- ✅ 3 môi trường: Development → Staging → Production
- ✅ Không production access ở GĐ6-GĐ7
- ✅ Không dữ liệu thật
- ✅ Audit log mọi write action
- ✅ Permission matrix chặt chẽ

---

## Công việc còn lại để hoàn tất

### GĐ8 — Chạy staging (✅ HOÀN TẤT)

| # | Việc | Ai làm | Kết quả |
|:-:|------|:------:|:-------:|
| 1 | Tạo GitHub repo `hung-aai-marketing-sales-opc` | 🔷 Codex | ✅ **DONE** — `HungDV297/hung-aai-marketing-sales-opc` |
| 2 | Push toàn bộ GĐ1-GĐ7 artifacts lên repo | 🔷 Codex | ✅ Cùng với #1 |
| 3 | Chạy campaign staging hoàn chỉnh | 🔷 Codex | ✅ **CAMP-2026-001** — brief→lead→qualify→proposal→onboarding |
| 4 | Đo KPI thực tế trên staging | 🔷 Codex | ✅ KPI_BASELINE + STAGING_DASHBOARD_EXPORT |
| 5 | Test tải cơ bản | 🔷 Codex | ✅ 100 reads, 0 lỗi, **avg 149.93ms**, max 230ms |
| 6 | Kiểm tra permission denial end-to-end | 🟢 LinhAn + 🟢 Codex | ✅ VyVy aggregate bị chặn, Delete 403, forbidden tools absent |
| 7 | Traceability test | 🟢 LinhAn + 🟢 Codex | ✅ 20 files, DATA_QUALITY + TRACEABILITY report |
| 8 | Đánh giá Production Readiness | 🟢 LinhAn + 👑 Hùng | ✅ **CONDITIONAL_READY** — Production chưa mở |

**3 điều kiện trước GĐ9 (Codex đề xuất):**
1. ✅ ~~GitHub repo — cần token anh cấp~~ **ĐÃ HOÀN TẤT** — `HungDV297/hung-aai-marketing-sales-opc`
2. 🔷 Fix MCP health check — sửa endpoint trả về PASS thật
3. 🔷 Thêm native Campaign relationship trong EspoCRM

**GĐ9 — Funnel Pilot (⬜ CHỜ LÀM)**

| # | Việc | Ai làm | Ghi chú |
|:-:|------|:------:|---------|
| 1 | Chọn 1 funnel cụ thể | 👑 Hùng | Ví dụ: "Auto Trading System Setup" funnel |
| 2 | AlexHormozi tạo brief + offer + lead magnet | 🔷 Codex | |
| 3 | ThaoTran tạo content package | 🔷 Codex | |
| 4 | NguyenPhuoc setup CRM tracking | 🔷 Codex | |
| 5 | VyVy xử lý lead giả → qualification → proposal | 🔷 Codex | |
| 6 | NguyenNga xử lý won → onboarding | 🔷 Codex | |
| 7 | Đo KPI funnel pilot | 🟢 LinhAn | |
| 8 | Retro + cải tiến workflow | 🟢 LinhAn + 👑 Hùng | |

### GĐ10 — Đo lường, nâng cấp, nhân bản

| # | Việc | Ai làm | Ghi chú |
|:-:|------|:------:|---------|
| 1 | Xây KPI dashboard | 🔷 Codex | Lead by source, pipeline velocity, conversion |
| 2 | Audit hiệu suất từng Agent | 🟢 LinhAn | Task completion rate, error rate, quality score |
| 3 | Cải tiến dựa trên data | 🔷 Codex + 🟢 LinhAn | Model change, skill upgrade, knowledge update |
| 4 | Mở rộng số lượng Agent | 🟢 LinhAn + 👑 Hùng | Nếu cần thêm vai trò |
| 5 | Tài liệu hóa quy trình OPC | 🟢 LinhAn | Cho các phòng khác (PhòngTrade, PhòngVậnHành) |

### Các việc technical khác

| # | Việc | Priority |
|:-:|------|:--------:|
| 1 | Fix EspoCRM API source field không set được qua REST | 🟡 Medium |
| 2 | Tạo SKILL.md cho các skill chưa có file (brand-voice, repurposing, ...) | 🟡 Medium |
| 3 | SSL cert thật cho Caddy staging (hiện dùng tls internal) | 🟢 Low |
| 4 | Xem xét Dockerize EspoCRM cho dễ deploy | 🟢 Low |
| 5 | Viết test automation cho regression testing | 🟢 Low |

---

## Tổng kết

| Hạng mục | Số lượng |
|----------|:--------:|
| GĐ đã hoàn tất | **7/10** (70%) |
| Files đã tạo | ~240 |
| Skills đã chuẩn hóa | 34 |
| Agent đã chứng nhận | 5 |
| Workflow staging | 10 |
| EspoCRM entities | 11 |
| Seed data | 50 leads, 10 contacts, 10 opps, 10 customers |
| **Còn lại: GĐ8→GĐ9→GĐ10** | **3 giai đoạn (Codex làm → LinhAn check → Hùng duyệt)** |

---

## GD8 update - 2026-06-18

Status: COMPLETED_STAGING_RUN_WITH_CONDITIONS

Summary:
- GD8 artifacts created under `GD8/`.
- Campaign `CAMP-2026-001` executed on staging with fake/masked data.
- EspoCRM/MCP function path verified through espocrm-mcp-minimal `.venv`.
- New staging Lead created: `6a340575bf37d254c`.
- Opportunity touched: `6a33f5c23bd192124`.
- Customer(Account) touched: `6a33f583b35c1d1b8`.
- Permission denial and delete block passed.
- Basic load test passed: 100 reads, 0 errors, avg 149.93ms.
- Production access remains blocked.

Pending before GD9:
- Create/push private GitHub repo `hung-aai-marketing-sales-opc` after GitHub auth is provided.
- Fix MCP health-check semantics.
- Add native EspoCRM Campaign relationship mapping.

---

## GD9 update - 2026-06-18

Status: CONTROLLED_STAGING_PILOT_COMPLETED

Summary:
- GD9 artifacts created under `GD9/`.
- Funnel pilot: Auto Trading System Setup Funnel.
- Campaign: `CAMP-2026-001` with native EspoCRM Campaign relationship.
- 5 staging pilot leads created.
- 5/5 leads linked to native Campaign.
- MQL: 3, SQL: 1, Nurture: 1, Disqualified: 1.
- Permission bypass: 0.
- External actions: 0.
- Production actions: 0.

Next step:
- Hung AAI review/approve one real-channel micro-pilot with manual approval gates.

