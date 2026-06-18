# escalation-management

## YAML Frontmatter

```yaml
name: escalation-management
description: "Khung quản lý và xử lý escalation: khi nào escalate, lên ai, format thế nào, và hậu xử lý"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools: [espocrm]
inputs:
  - escalation_trigger
  - customer_data
  - previous_actions
outputs:
  - escalation_level
  - escalation_report
  - resolution_tracking
attribution: "Dựa trên citizenjosh/customer-success-skills"
```

## 1. Escalation là gì

Escalation là quy trình đưa vấn đề vượt quá thẩm quyền của NguyenNga lên cấp cao hơn (LinhAn → Hùng AAI). Không phải thất bại — mà là bảo vệ khách hàng và doanh nghiệp.

## 2. Các mức escalation

| Mức | Mô tả | Escalate lên | Thời gian phản hồi |
|:---:|-------|-------------|:------------------:|
| **L1** | Vấn đề nằm trong Role Spec nhưng cần quyết định | LinhAn | <24h |
| **L2** | Vấn đề ảnh hưởng tài chính, pháp lý, hoặc quan hệ KH | LinhAn → Hùng AAI | <4h |
| **L3** | Khủng hoảng (dữ liệu rò rỉ, khiếu nại pháp lý, truyền thông) | Hùng AAI ngay lập tức | <1h |

## 3. Escalation triggers (bắt buộc escalate, không tự xử lý)

| Trigger | Mức | Lý do |
|---------|:---:|-------|
| Khách yêu cầu **hoàn tiền** | L2 | Quyền quyết định thuộc Hùng |
| Khách yêu cầu **thay đổi gói sản phẩm** không có trong catalog | L1 | Cần LinhAn duyệt |
| Khách **đe dọa kiện** hoặc báo pháp lý | L3 | Ngay lập tức |
| Phát hiện **dữ liệu khách bị lộ** | L3 | Ngay lập tức |
| Khách có **health_score <40** và chưa respond sau 2 lần can thiệp | L2 | Cần chiến lược giữ chân đặc biệt |
| **Case study chưa verified** bị yêu cầu công khai | L1 | Cần xác minh |
| Knowledge có **hai thông tin mâu thuẫn** (VD: hai giá khác nhau) | L1 | Không tự chọn |

## 4. Format báo cáo escalation

```markdown
## Escalation Report

**Ngày:** YYYY-MM-DD HH:MM
**Từ:** NguyenNga
**Lên:** [LinhAn / Hùng AAI]
**Mức:** L[1/2/3]

### Tình huống
[Mô tả ngắn gọn vấn đề]

### Dữ liệu
- Khách hàng: [ID / tên]
- Sản phẩm: [MQL5 / OPC / Custom Bot]
- Health score: [số]
- Lịch sử can thiệp: [tóm tắt]

### Hành động đã làm
- [x] Đã kiểm tra thông tin
- [x] Đã đối chiếu Knowledge
- [ ] Đã thông báo khách (nếu phù hợp)

### Đề xuất
[Các phương án đề xuất]

### Khẩn cấp
[Thời hạn cần phản hồi]
```

## 5. Quy trình escalation

```
Phát hiện trigger
       ↓
Kiểm tra lại Knowledge + Role Spec (tránh false positive)
       ↓
Tạo Escalation Report
       ↓
Gửi cho LinhAn (L1) hoặc LinhAn + Hùng (L2/L3)
       ↓
Chờ quyết định
       ↓
Thực thi quyết định + Log CRM
       ↓
Theo dõi kết quả
       ↓
Đóng escalation (khi vấn đề resolved)
```

## 6. CRM Tracking

| Trường | Mô tả |
|--------|-------|
| `escalation_id` | Mã định danh |
| `escalation_level` | L1/L2/L3 |
| `trigger_type` | Loại trigger |
| `escalated_to` | Người nhận |
| `status` | Open/In Progress/Resolved/Closed |
| `resolution` | Kết quả |
| `resolved_at` | Ngày resolve |
| `learnings` | Bài học để tránh tái diễn |

## 7. Checklist

- [ ] Đã xác định đúng trigger?
- [ ] Đã kiểm tra lại Knowledge trước khi escalate?
- [ ] Đã đối chiếu Role Spec?
- [ ] Báo cáo đầy đủ thông tin?
- [ ] Đã escalate đúng mức?
- [ ] Đã log CRM?
- [ ] Đã theo dõi resolution?
- [ ] Đã ghi nhận bài học?

## 8. Nguyên tắc

- Escalate sớm còn hơn trễ
- Không giấu vấn đề vì sợ "làm phiền"
- Mỗi escalation là cơ hội cải thiện hệ thống
- Sau khi resolve: ghi nhận learnings → cập nhật FAQ/KB
- Không tự ý hứa với khách trong khi chờ quyết định

---

*Dựa trên citizenjosh/customer-success-skills — Việt hóa cho Hùng AAI*
