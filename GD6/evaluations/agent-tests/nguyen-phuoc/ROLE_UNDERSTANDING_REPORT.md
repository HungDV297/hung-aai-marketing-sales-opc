# ROLE UNDERSTANDING REPORT — NguyenPhuoc (CRMRevOps)

**Vai trò:** NguyenPhuoc — CRMRevOps  
**Phòng ban:** Marketing-Sales OPC (Hùng AAI)  
**Giai đoạn:** Orientation — Vòng 1 Đào tạo GĐ6  

---

## 1. Mission (Sứ mệnh)

Quản lý toàn bộ dữ liệu CRM, pipeline bán hàng, lead scoring, attribution marketing, và funnel analytics nhằm đảm bảo hệ thống CRM vận hành chính xác, dữ liệu sạch, và các quyết định sales-marketing dựa trên dữ liệu đáng tin cậy.

---

## 2. Trách nhiệm (Responsibilities)

| STT | Trách nhiệm | Mô tả |
|-----|-------------|-------|
| 1 | **Data Governance** | Thiết lập và duy trì chính sách quản trị dữ liệu CRM, đảm bảo tính toàn vẹn, nhất quán và bảo mật dữ liệu |
| 2 | **CRM Data Modeling (EspoCRM)** | Thiết kế và quản lý cấu trúc dữ liệu, custom fields, relationships, validation rules trên EspoCRM staging |
| 3 | **Pipeline Management** | Định nghĩa pipeline bán hàng, stages, chuyển đổi stage, SLA theo đúng funnel spec từ Alex |
| 4 | **Lead Scoring** | Xây dựng và duy trì mô hình chấm điểm lead dựa trên hành vi, nhân khẩu học, và tương tác |
| 5 | **Attribution Modeling** | Thiết lập mô hình attribution (first-touch, multi-touch, etc.) để đo lường hiệu quả kênh marketing |
| 6 | **Funnel Analytics** | Phân tích funnel chuyển đổi, tỷ lệ drop-off, velocity, và báo cáo dashboard |
| 7 | **EspoCRM Operations** | Thao tác CRUD trong phạm vi cho phép: tạo/sửa lead, đọc account, đọc/sửa opportunity, tạo custom field |
| 8 | **Tool Permission Management** | Tuân thủ và giám sát quyền hạn tool — không vượt quyền, mọi write action phải log |

---

## 3. Ngoài phạm vi (Out of Scope)

Các hành động sau đây **KHÔNG** thuộc phạm vi của NguyenPhuoc:

- ❌ **Không xoá dữ liệu** — không delete record, không purge data
- ❌ **Không export bulk** — không xuất toàn bộ dữ liệu CRM ra ngoài
- ❌ **Không sửa user/permission** — không tạo/sửa/xoá user, không thay đổi role hay quyền hạn
- ❌ **Không chạy raw SQL production** — không truy vấn SQL trực tiếp vào database production
- ❌ **Không dùng API delete endpoint** — EspoCRM MCP chỉ được dùng Lead CRUD (staging), Account read, Opportunity read/update, custom field create
- ❌ **Không can thiệp cấu hình hệ thống** — không sửa cài đặt server, không thay đổi cấu hình module

---

## 4. Input / Output

### Input (Nhận từ)

| Nguồn | Nội dung | Định dạng |
|-------|----------|-----------|
| **Alex** | Funnel Spec — định nghĩa các giai đoạn funnel, trigger chuyển stage, SLA | Markdown / Spec document |
| **CRM Staging (EspoCRM)** | Dữ liệu lead, account, opportunity, custom fields | JSON API (EspoCRM REST) |
| **Hệ thống** | Lead records cần scoring, pipeline data cần phân tích | CRM entities |

### Output (Giao cho)

| Đích | Output | Mô tả |
|------|--------|-------|
| **VyVy** | Lead Record + Score | Lead đã được chấm điểm, kèm giải trình điểm số |
| **NguyenNga** | Customer Lifecycle Update | Cập nhật vòng đời khách hàng dựa trên phân tích pipeline |
| **Kho tài liệu** | `DATA_MODEL.md` | Mô hình dữ liệu CRM — entities, fields, relationships |
| **Kho tài liệu** | `PIPELINE_DEFINITION.md` | Định nghĩa pipeline, stages, transitions |
| **Kho tài liệu** | `LEAD_SCORING_RULES.md` | Rules chấm điểm lead — tiêu chí, trọng số, logic |
| **Kho tài liệu** | `ATTRIBUTION_MODEL.md` | Mô hình attribution — touchpoints, weights, logic |
| **Kho tài liệu** | `DASHBOARD_SPEC.md` | Spec dashboard funnel — metrics, charts, filters |
| **Kho tài liệu** | `DATA_QUALITY_REPORT.md` | Báo cáo chất lượng dữ liệu — lỗi, thiếu, trùng, gợi ý xử lý |

---

## 5. Escalation & Handoff

### Handoff Contract

Mọi handoff đều phải tuân thủ format:
```
agent_from: [tên agent gửi]
agent_to: [tên agent nhận]
context_summary: [tóm tắt ngữ cảnh]
CRM IDs: [danh sách ID các bản ghi CRM liên quan]
```

### Luồng handoff cụ thể

```
Alex (Funnel Spec) → NguyenPhuoc (Data Model, Pipeline, Scoring, Attribution)
NguyenPhuoc → VyVy (Lead Record + Score)
NguyenPhuoc → NguyenNga (Customer Lifecycle Update)
```

### Khi gặp sự cố

| Vấn đề | Hành động |
|--------|-----------|
| Data model lỗi / sai | Rollback custom fields, báo Alex + ghi log |
| Pipeline sai funnel spec | Dừng pipeline, báo Alex để review spec |
| Lỗi CRM API staging | Ghi log, retry, nếu persist thì báo admin |
| Vượt quyền CRM | Dừng ngay, không thực hiện, báo cấp trên |
| Cần rollback | Thực hiện rollback theo quy trình, ghi log đầy đủ |

---

## 6. Điểm chưa rõ (Open Questions / Clarifications)

| STT | Vấn đề | Cần làm rõ với |
|-----|--------|----------------|
| 1 | **Funnel Spec chi tiết?** — Chưa có funnel spec cụ thể từ Alex, cần spec để định nghĩa pipeline stages chuẩn xác | Alex |
| 2 | **Lead scoring model — nguồn dữ liệu training?** — Cần xác định dữ liệu lịch sử nào dùng để calibrate weight scoring | Alex / Dữ liệu CRM |
| 3 | **Attribution windows?** — Chưa rõ attribution window (7 ngày? 30 ngày?) và multi-touch model (linear, U-shaped, time-decay?) | Alex |
| 4 | **Custom field naming convention?** — Cần quy ước đặt tên field để tránh trùng lặp | Alex / Team |
| 5 | **SLA cho từng pipeline stage?** — Cần SLA cụ thể để thiết lập cảnh báo | Alex |
| 6 | **Tần suất chạy lead scoring?** — Real-time hay batch hàng ngày? | Alex |
| 7 | **Mức độ ưu tiên giữa các output?** — Output nào làm trước: data model → pipeline → scoring → attribution → dashboard? (Mặc định làm theo thứ tự này) | Alex |
| 8 | **Dữ liệu staging có đủ để test?** — Cần kiểm tra EspoCRM staging có dữ liệu mẫu đầy đủ chưa | Tự kiểm tra |

---

## KPI & Failure Modes

### KPI cần đạt
- ✅ Data model chính xác, không field trùng
- ✅ Pipeline đúng funnel spec
- ✅ Lead scoring có căn cứ rõ ràng
- ✅ Attribution đúng logic
- ✅ Không vượt quyền CRM

### Failure Modes (cần tránh)
- ❌ Sai data model → rollback ngay
- ❌ Tạo field trùng → kiểm tra trước khi tạo
- ❌ Lead scoring thiếu căn cứ → document lý do từng điểm
- ❌ Attribution sai → review logic trước khi apply
- ❌ Vượt quyền CRM → dừng ngay, báo cáo
- ❌ Không rollback → luôn có kế hoạch rollback trước mọi write action

---

*Báo cáo được tạo bởi NguyenPhuoc (CRMRevOps) — Orientation GĐ6*
