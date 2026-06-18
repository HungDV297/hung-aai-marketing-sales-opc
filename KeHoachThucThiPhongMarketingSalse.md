# KẾ HOẠCH — PHÒNG MARKETING-SALES OPC (AI Agent)

> **Mô hình:** OPC vận hành bằng AI Agent — không tuyển nhân sự
> **Người phụ trách:** LinhAn — Chief Marketing & Sales Orchestrator
> **Owner:** Đinh Văn Hùng (Hùng AAI)
> **CRM:** EspoCRM
> **Ngày lập:** 2026-06-18

---

## CÔNG THỨC ĐÚNG

```
Tạo đúng Agent → Trang bị Skill PRO → Kết nối hệ thống
→ Triển khai thực chiến → Đánh giá & Nâng cấp
```

| Cách gọi | Ý nghĩa trong OPC AI |
|----------|---------------------|
| "Tuyển dụng" | Tạo/chọn đúng Agent cho đúng vai trò |
| "Đào tạo" | Tìm, audit, import và nâng cấp Skill |
| "Giao hệ thống" | Cấp repo, tool, knowledge, memory, quyền, SOP |
| "Triển khai" | Giao nhiệm vụ thật, chạy workflow, đo KPI |

---

## 1. SƠ ĐỒ TỔ CHỨC

```
Hùng AAI
Owner — Chiến lược — Phê duyệt
        │
        ▼
LinhAn
Chief Marketing & Sales Orchestrator
        │
 ┌──────┼────────┬─────────┬──────────┐
 ▼      ▼        ▼         ▼          ▼
Growth  Content  CRM/RevOps SalesOps  Customer
Strategist Ops   Agent      Agent     Success
Agent                                    Agent
        │
        ▼
NguyenLinh
Web — CRM — Automation — Integration
```

---

## 2. 5 AGENT LÕI CẦN TẠO

| Agent | Vai trò | Skill chính |
|-------|---------|------------|
| **GrowthStrategist** | Nghiên cứu thị trường, ICP, offer, funnel | Market research, competitor analysis, funnel design |
| **ContentOps** | Kế hoạch & sản xuất nội dung đa kênh | Copywriting, video scripting, SEO, content calendar |
| **CRMRevOps** | Quản lý CRM, lead, pipeline, automation | CRM data model, lead scoring, workflow, dashboard |
| **SalesOps** | Qualification, follow-up, proposal, hỗ trợ chốt | Discovery, objection handling, sales playbook |
| **CustomerSuccess** | Onboarding, chăm sóc, renewal, referral | Onboarding, retention, support, referral |

**NguyenLinh** phụ trách: Website, CRM, API, n8n, Tracking, Automation, Hạ tầng.

---

## 3. LỘ TRÌNH 10 GIAI ĐOẠN

```
GĐ0: AUDIT              GĐ5: NẠP KNOWLEDGE
GĐ1: THIẾT KẾ TỔ CHỨC   GĐ6: ĐÀO TẠO & ĐÁNH GIÁ
GĐ2: ROLE SPECS         GĐ7: THIẾT LẬP CRM + REPO
GĐ3: TÌM & AUDIT SKILL  GĐ8: STAGING
GĐ4: IMPORT & TÙY BIẾN  GĐ9: FUNNEL PILOT
                        GĐ10: ĐO LƯỜNG & NÂNG CẤP
```

---

## 4. CHI TIẾT TỪNG GIAI ĐOẠN

### GĐ0: AUDIT MỤC TIÊU & TÀI SẢN

| # | Task | Output |
|---|------|--------|
| 0.1 | Kiểm kê sản phẩm/dịch vụ hiện có | Product Map |
| 0.2 | Kiểm kê kênh hiện có (Web, FB, YT, TikTok...) | Channel Inventory |
| 0.3 | Kiểm kê nội dung, tài liệu, lead magnet | Content Inventory |
| 0.4 | Xác định ICP & persona | Persona Map |
| 0.5 | Vẽ customer journey hiện tại | Journey Map |
| 0.6 | Xác định điểm thất thoát | Gap Report |

---

### GĐ1: THIẾT KẾ TỔ CHỨC AGENT

| # | Task | Output |
|---|------|--------|
| 1.1 | Xác nhận 5 agent lõi + NguyenLinh | Org Chart |
| 1.2 | Phân định ranh giới trách nhiệm | RACI Matrix |
| 1.3 | Thiết lập quy tắc phối hợp | Collaboration Rules |
| 1.4 | Định nghĩa luồng escalation | Escalation Path |

---

### GĐ2: AGENT ROLE SPECIFICATIONS

Mỗi Agent cần Role Spec với đầy đủ:

```markdown
- Tên Agent
- Mission
- Phạm vi trách nhiệm
- Đầu vào / Đầu ra
- Công cụ được dùng
- Knowledge được truy cập
- Skill bắt buộc
- KPI
- Điều cấm
- Khi nào escalation
- Agent phối hợp
```

| # | Task |
|---|------|
| 2.1 | Role Spec: GrowthStrategist |
| 2.2 | Role Spec: ContentOps |
| 2.3 | Role Spec: CRMRevOps |
| 2.4 | Role Spec: SalesOps |
| 2.5 | Role Spec: CustomerSuccess |

---

### GĐ3: TÌM & AUDIT SKILL

| # | Task | Output |
|---|------|--------|
| 3.1 | Lập danh sách Skill cần cho từng Agent | Skill Matrix |
| 3.2 | Tìm nguồn Skill (GitHub, Higgsfield, Hermes...) | Source List |
| 3.3 | Audit từng Skill: nguồn, license, bảo mật, chất lượng | Audit Report |
| 3.4 | Phân loại: Import-ready / Cần tùy biến / Tự xây | Classification |

**Tiêu chí audit Skill:**

| Tiêu chí | Câu hỏi |
|----------|---------|
| Nguồn | Repo có uy tín không? |
| Bảo trì | Còn cập nhật không? |
| License | Được phép dùng & chuyển giao? |
| Bảo mật | Có script nguy hiểm không? |
| Chất lượng | Có output mẫu không? |
| Phù hợp | Phù hợp thị trường VN không? |
| Đo lường | Có eval/test không? |
| Tích hợp | Chạy được với Hermes không? |

---

### GĐ4: IMPORT & TÙY BIẾN SKILL

| # | Task |
|---|------|
| 4.1 | Import Skills đã audit đạt |
| 4.2 | Tùy biến Skills cho phù hợp thương hiệu Hùng AAI |
| 4.3 | Viết Skills còn thiếu (tự xây) |
| 4.4 | Lưu vào repo: `imported/`, `customized/`, `deprecated/` |

---

### GĐ5: NẠP KNOWLEDGE & KẾT NỐI TOOL

| # | Task | Agent nhận |
|---|------|-----------|
| 5.1 | Brand Knowledge (Hùng AAI, brand voice) | Tất cả |
| 5.2 | Product Catalog (sản phẩm, giá, offer) | Growth, Sales, CS |
| 5.3 | Customer Personas & ICP | Tất cả |
| 5.4 | Case Studies | Sales, Content |
| 5.5 | Compliance (quy định tài chính) | Tất cả |
| 5.6 | FAQ | Sales, CS |
| 5.7 | Content Library (bài đã xuất bản) | ContentOps |
| 5.8 | Kết nối Tool (CRM, web, email, Telegram) | CRMRevOps, NguyenLinh |

---

### GĐ6: ĐÀO TẠO & ĐÁNH GIÁ AGENT

Mỗi Agent phải vượt qua:

| # | Bài test | Hình thức |
|---|----------|-----------|
| 6.1 | Entry Test — kiến thức cơ bản | 50 câu quiz |
| 6.2 | Skill Test — từng skill riêng | Bài thực hành |
| 6.3 | Scenario Test — xử lý tình huống thật | Mock scenario |
| 6.4 | Hallucination Test — phát hiện bịa đặt | Edge case test |
| 6.5 | Compliance Test — tuân thủ quy định | Rule check |
| 6.6 | Tool Test — sử dụng tool thành thạo | Operation test |
| 6.7 | Collaboration Test — phối hợp đa Agent | Multi-agent test |

**Điều kiện pass:** ≥80% mỗi bài test. Chưa pass → không vào production.

---

### GĐ7: THIẾT LẬP HỆ THỐNG

| # | Task | Thực hiện |
|---|------|-----------|
| 7.1 | Tạo repo `hung-aai-marketing-sales-opc` | LinhAn |
| 7.2 | Tạo cấu trúc thư mục đầy đủ | LinhAn |
| 7.3 | Cài EspoCRM trên VPS riêng (Docker) | NguyenLinh |
| 7.4 | Thiết kế CRM Data Model + Pipeline | CRMRevOps + NguyenLinh |
| 7.5 | Cài n8n + workflow cơ bản | NguyenLinh |
| 7.6 | Phân quyền Agent trong CRM | LinhAn |
| 7.7 | Backup & Recovery test | NguyenLinh |

---

### GĐ8: STAGING

| # | Task |
|---|------|
| 8.1 | Tạo môi trường staging (CRM riêng, data giả) |
| 8.2 | Chạy đầy đủ workflow: content → lead → follow-up |
| 8.3 | Kiểm tra phối hợp đa Agent |
| 8.4 | Phát hiện lỗi → sửa |
| 8.5 | Test escalation |
| 8.6 | Ký duyệt "Ready for Production" |

---

### GĐ9: FUNNEL PILOT

| # | Task |
|---|------|
| 9.1 | Chọn 1 sản phẩm cốt lõi |
| 9.2 | Chạy 1 funnel hoàn chỉnh (30 ngày) |
| 9.3 | Theo dõi KPI từng Agent |
| 9.4 | Review & điều chỉnh |

---

### GĐ10: ĐO LƯỜNG & NÂNG CẤP

| # | Task |
|---|------|
| 10.1 | Dashboard KPI tổng thể |
| 10.2 | Đánh giá hiệu suất từng Agent |
| 10.3 | Xác định Agent cần nâng cấp/thay thế |
| 10.4 | Đóng gói SOP → sản phẩm B2B |

---

## 5. REPO CẤU TRÚC

```
hung-aai-marketing-sales-opc/
├── agents/              ← Agent definitions
│   ├── linh-an-orchestrator/
│   ├── growth-strategist/
│   ├── content-ops/
│   ├── crm-revops/
│   ├── sales-ops/
│   └── customer-success/
├── skills/              ← Skill catalog
│   ├── imported/
│   ├── customized/
│   ├── evaluations/
│   └── deprecated/
├── knowledge/           ← Brand, sản phẩm, persona
├── crm/                 ← Schema, pipeline, scoring
├── workflows/           ← Content, lead-gen, sales
├── evaluations/         ← Bài test agent
├── governance/          ← Permissions, escalation
├── analytics/           ← KPI, dashboards
└── deployments/         ← Dev, staging, production
```

---

## 6. ESPOCRM SETUP

| Thành phần | Specs |
|------------|-------|
| VPS | Riêng, ≥ 2GB RAM |
| Stack | Docker: EspoCRM + MariaDB + Redis |
| License | AGPLv3 |
| Pipeline | New → Contacted → MQL → SQL → Booking → Proposal → Won/Lost → Nurture |

---

## 7. KPI THEO AGENT

| Agent | KPI chính |
|-------|-----------|
| **GrowthStrategist** | Insight sử dụng được, giả thuyết kiểm chứng, campaign đề xuất |
| **ContentOps** | Tỷ lệ nội dung duyệt, lead từ content, đúng brand voice |
| **CRMRevOps** | Lead có nguồn >95%, dữ liệu trùng <2%, workflow success rate |
| **SalesOps** | MQL→SQL, Proposal→Won, CRM cập nhật chính xác |
| **CustomerSuccess** | Onboarding completion, retention, referral, thời gian phản hồi |

---

## 8. BA MÔI TRƯỜNG TRIỂN KHAI

| Môi trường | Mục đích | Dữ liệu | Hành động ngoài |
|------------|----------|---------|:---:|
| **Development** | Học skill, đọc knowledge | Giả lập | ❌ Không |
| **Staging** | Test workflow đầy đủ | Ẩn danh | ❌ Không |
| **Production** | Vận hành thật | Thật | ✅ Có (giới hạn) |

---

## 9. HÀNG RÀO AN TOÀN

### Agent KHÔNG được tự ý:
- Thay đổi giá, chạy quảng cáo, gửi hàng loạt
- Công bố lợi nhuận, xuất/xóa dữ liệu khách hàng
- Ký hợp tác, thay đổi offer, đăng nội dung chưa duyệt

### Production Agent phải có:
- Log, approval, quota, rollback, owner

---

## 10. HÀNH ĐỘNG TIẾP THEO

1. **Hùng phê duyệt kế hoạch OPC**
2. **Bắt đầu GĐ0: Audit hiện trạng**
3. **GĐ1-GĐ2: Thiết kế tổ chức + Role Specs**
4. **GĐ3-GĐ4: Tìm & Import Skills**

---

> *"Tuyển Agent → Huấn luyện bằng Skill → Trang bị hệ thống → Giao nhiệm vụ → Đo hiệu suất → Tiến hóa Agent"*
