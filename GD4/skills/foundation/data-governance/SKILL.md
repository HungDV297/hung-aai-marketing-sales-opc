---
name: data-governance
description: "Khung quản trị dữ liệu cho phòng Marketing-Sales OPC: phân loại, bảo vệ, kiểm soát truy cập và tuân thủ dữ liệu khách hàng tại Việt Nam"
version: 1.0.0-dev
agent: NguyenPhuoc
category: Foundation/Data
tools:
  - espocrm
  - file
inputs:
  - data_asset
  - access_request
  - compliance_requirement
outputs:
  - governance_policy
  - access_decision
  - compliance_report
---

# Data Governance — Quản Trị Dữ Liệu Phòng Marketing-Sales

## Tổng Quan

Skill `data-governance` là khung quản trị dữ liệu nền tảng cho phòng Marketing-Sales Hùng AAI. Mọi thao tác thu thập, lưu trữ, truy cập, xử lý và xóa dữ liệu khách hàng PHẢI tuân thủ chính sách này.

Mục tiêu: (1) Bảo vệ dữ liệu cá nhân theo NĐ 13/2023/NĐ-CP; (2) Dữ liệu sạch, chính xác cho marketing-sales; (3) Kiểm soát truy cập least privilege; (4) Audit trail đầy đủ.

Người chịu trách nhiệm chính: **NguyenPhuoc** (Data Governance Lead).

---

## Phần 1: Phân Loại Dữ Liệu

### 1.1 PII — Personally Identifiable Information (CRITICAL)

Dữ liệu định danh cá nhân — bảo vệ cao nhất. Gồm: họ tên, SĐT, email, CMND/CCCD, địa chỉ, ngày sinh. Mã hóa AES-256 at rest. SĐT/CCCD mask khi hiển thị (chỉ hiện 3 số cuối với SĐT, KHÔNG hiển thị CCCD trên UI).

**Quy tắc PII:** Không export raw ra file không mã hóa. Không gửi qua email/Zalo không mã hóa. Log MỌI lần truy cập. Chia sẻ bên thứ 3 phải có DPA (Data Processing Agreement).

### 1.2 Behavioral Data (HIGH)

Lịch sử mua hàng, page view, tương tác email/social, lead score, hành vi in-app. Dùng cho personalization, segmentation, lead scoring. Aggregate report không chứa PII. Không chia sẻ raw cho bên thứ 3.

### 1.3 Financial Data (CRITICAL)

Giá trị giao dịch, phương thức thanh toán, trạng thái thanh toán (thành công/pending/refund), lịch sử giá. Mã hóa at rest và in transit. Chỉ NguyenPhuoc + Kế toán truy cập raw. Agent khác chỉ xem aggregate.

### 1.4 Internal Data (MEDIUM)

SOP, script sales, content library, KPI agent, chiến lược giá. SOP/Script: toàn bộ agent đọc. Chiến lược giá: chỉ LinhAn + NguyenPhuoc.

### 1.5 Tổng Hợp Sensitivity

| Phân loại | Độ nhạy | Mã hóa | Audit log | Export được? |
|-----------|---------|--------|-----------|-------------|
| PII | CRITICAL | Bắt buộc | Mọi lần truy cập | Chỉ sau phê duyệt + mã hóa |
| Behavioral | HIGH | Khuyến nghị | Truy cập raw | Aggregate OK |
| Financial | CRITICAL | Bắt buộc | Mọi lần truy cập | Không (trừ kế toán) |
| Internal | MEDIUM | Không bắt buộc | Restricted data | Theo role |

---

## Phần 2: Nguyên Tắc Quản Trị

### 2.1 Least Privilege

Mỗi agent CHỈ được cấp quyền tối thiểu cần cho công việc. Mặc định DENY ALL. Review quyền hàng quý — thu hồi quyền không còn cần. Admin toàn bộ: DUY NHẤT NguyenPhuoc.

### 2.2 Need-to-Know

Có quyền ≠ được xem tùy tiện. VyVy: chỉ lead được assign. AlexH: aggregate, không drill-down ra PII. Data exploration "tò mò" là VI PHẠM → ghi audit log.

### 2.3 Audit Trail

Mọi thao tác trên PII và Financial: ghi ai, khi nào, làm gì, dữ liệu nào, kết quả. Chi tiết tại Phần 4.

### 2.4 Data Minimization

Chỉ thu thập dữ liệu thực sự cần. Mỗi trường trong form phải có lý do chính đáng. Trường không dùng 6 tháng → xóa khỏi schema.

### 2.5 Purpose Limitation

Dữ liệu chỉ dùng cho mục đích đã khai báo. Không dùng SĐT khách newsletter để chạy ads. Thay đổi mục đích → cần consent mới.

---

## Phần 3: Quyền Truy Cập Theo Agent

### 3.1 AlexH — Strategy & Analytics

| PII | Behavioral | Financial | Internal |
|-----|-----------|-----------|----------|
| DENY | READ aggregate | READ aggregate | READ/WRITE |

Phân tích xu hướng, tối ưu chiến dịch. Xem dashboard, không export raw, không truy cập hồ sơ cá nhân.

### 3.2 ThaoT — ContentOps Lead

| PII | Behavioral | Financial | Internal |
|-----|-----------|-----------|----------|
| DENY | READ persona (ẩn danh) | DENY | READ/WRITE |

Tạo nội dung dựa trên chân dung khách hàng ẩn danh (vd: "Nam, 30-35t, HCM, quan tâm forex"). Không biết persona là ai.

### 3.3 NguyenP — Data Governance Lead

FULL ADMIN toàn bộ: PII, Behavioral, Financial, Internal (read/write/export/delete). Phê duyệt mọi access request. Audit định kỳ. Data hygiene. Đầu mối cơ quan chức năng.

### 3.4 VyVy — Sales Representative

| PII | Behavioral | Financial | Internal |
|-----|-----------|-----------|----------|
| R/W lead assigned (SĐT mask) | READ lead assigned | DENY (status only) | READ |

Chỉ truy cập lead trong pipeline của mình. Không tìm kiếm lead của agent khác. Không export danh sách lead. SĐT hiển thị `0903***789`.

### 3.5 NguyenN — Customer Success

| PII | Behavioral | Financial | Internal |
|-----|-----------|-----------|----------|
| READ customer profile (mask) | READ | DENY | READ |

Hỗ trợ khách đã mua, giải đáp, upsell. Chỉ customer (đã mua), không truy cập lead. SĐT mask. Ghi chú OK nhưng không sửa PII.

### 3.6 Bảng Tổng Hợp

| Agent | PII | Behavioral | Financial | Internal |
|-------|-----|-----------|-----------|----------|
| AlexH | DENY | Aggregate | Aggregate | R/W |
| ThaoT | DENY | Persona ẩn danh | DENY | R/W |
| NguyenP | FULL ADMIN | FULL ADMIN | FULL ADMIN | FULL ADMIN |
| VyVy | R/W assigned (mask) | READ assigned | Status only | READ |
| NguyenN | READ customer (mask) | READ | DENY | READ |

---

## Phần 4: Audit Log

### 4.1 Cấu Trúc Bản Ghi

| Trường | Mô tả | Ví dụ |
|--------|-------|-------|
| timestamp | Thời điểm | 2026-06-18T14:32:05+07 |
| agent | Người thực hiện | VyVy |
| action | Loại thao tác | READ / WRITE / EXPORT / DELETE |
| resource | Loại dữ liệu | PII / BEHAVIORAL / FINANCIAL |
| record_id | ID bản ghi | lead_12345 |
| detail | Mô tả | "Xem hồ sơ Nguyễn Văn A" |
| result | Kết quả | SUCCESS / DENIED |
| ip_address | IP agent | 192.168.1.100 |
| justification | Lý do | "Tư vấn khóa Forex Basic" |

### 4.2 Sự Kiện Bắt Buộc Ghi Log

Mọi truy cập PII (kể cả bị từ chối), Financial data, export (bất kể loại), sửa/xóa dữ liệu, access request, thay đổi phân quyền.

### 4.3 Audit Review

| Tần suất | Người thực hiện | Nội dung |
|----------|----------------|----------|
| Hàng tuần | NguyenPhuoc | Review log PII & Financial |
| Hàng tháng | NguyenPhuoc + LinhAn | Pattern bất thường |
| Hàng quý | NguyenPhuoc | Báo cáo ban giám đốc |

### 4.4 Cảnh Báo Bất Thường

- 1 agent truy cập >50 PII records/giờ.
- Truy cập ngoài giờ hành chính (22:00-06:00) vào PII.
- Export >100 records.
- 3 lần DENIED liên tiếp.
- IP không quen thuộc.

→ Cảnh báo gửi NguyenPhuoc qua Slack/Email ngay lập tức.

---

## Phần 5: Data Hygiene

### 5.1 Deduplication

Trùng SĐT (đã chuẩn hóa) hoặc email (lowercase) → merge. Trùng họ tên + ngày sinh → flag review thủ công. Tự động chạy 02:00 Chủ Nhật hàng tuần.

**Quy trình merge:** Giữ bản ghi cũ nhất → merge behavioral → ghi chú "Merged from lead_XXXXX" → soft-delete bản trùng (giữ 30 ngày).

### 5.2 Chuẩn Hóa

**SĐT:** Chuẩn `0xxxxxxxxx`. Tự động chuyển `+84` → `0`. Loại bỏ khoảng trắng, gạch ngang. Flag SĐT <10 hoặc >11 chữ số.

**Email:** Lowercase, trim. Flag: thiếu @, domain không tồn tại, disposable email.

**Họ tên:** Viết hoa chữ cái đầu. Tách họ/tên riêng để xưng hô (Anh/Chị + Tên).

### 5.3 Xóa Dữ Liệu Cũ

| Điều kiện | Hành động | Tần suất |
|-----------|-----------|----------|
| Lead không tương tác >24 tháng | Hard delete PII, giữ behavioral aggregate | Hàng tháng |
| Email bounce 3 lần | Flag invalid, ngừng gửi | Ngay |
| SĐT không liên lạc được 3 lần | Flag invalid | Ngay |
| Khách yêu cầu xóa dữ liệu | Xóa trong 72h (NĐ 13) | Theo yêu cầu |

---

## Phần 6: Compliance — Tuân Thủ Pháp Luật VN

### 6.1 Nghị Định 13/2023/NĐ-CP (hiệu lực 01/07/2023)

**Yêu cầu chính áp dụng:**

1. **Consent:** Phải có đồng ý rõ ràng trước khi thu thập. Lưu trữ và chứng minh được.
2. **Quyền được biết:** Khách hàng biết dữ liệu nào đang bị thu thập, mục đích gì.
3. **Quyền xóa dữ liệu:** Thực hiện trong 72h từ yêu cầu hợp lệ.
4. **Thông báo vi phạm:** Báo Bộ Công An trong 72h nếu xảy ra breach.
5. **Dữ liệu trẻ em:** Người <16t cần consent cha mẹ.
6. **Dữ liệu nhạy cảm:** Tài chính/tín dụng → bảo vệ tăng cường.

### 6.2 Consent Management

Form đăng ký PHẢI có: checkbox đồng ý (KHÔNG pre-tick), link Chính Sách Bảo Mật, mục đích thu thập rõ ràng, cho phép rút consent.

**Lưu trữ consent:** Timestamp, phiên bản chính sách, kênh thu thập.

### 6.3 Quy Trình Xóa Dữ Liệu

1. Tiếp nhận → chuyển NguyenPhuoc ngay.
2. Xác minh danh tính trong 24h.
3. Hard delete PII khỏi CRM, xóa khỏi email/Zalo/Facebook Audience.
4. Giữ behavioral aggregate ẩn danh.
5. Gửi email xác nhận cho khách.
6. **Thời hạn: ≤ 72 giờ.**

### 6.4 Data Breach Response

| Mốc thời gian | Hành động |
|--------------|-----------|
| 0-15 phút | NguyenPhuoc cô lập hệ thống |
| 0-2 giờ | Đánh giá phạm vi breach |
| 2-24 giờ | Báo Bộ Công An (nếu ≥100 PII records) |
| 24-72 giờ | Thông báo chủ thể bị ảnh hưởng |
| Sau 72h | Post-mortem, cập nhật biện pháp |

---

## Phần 7: Data Retention

### 7.1 Chính Sách Lưu Trữ

| Loại | Thời gian lưu trữ | Sau thời hạn |
|------|------------------|-------------|
| Lead (chưa mua) | Đang tương tác: vô hạn. Không tương tác >6 tháng | **Anonymize:** xóa PII, giữ behavioral |
| Customer (đã mua) | Đang hoạt động: vô hạn. Ngừng >12 tháng | **Archive:** giữ PII mã hóa, hạn chế truy cập |
| Transaction log | Tối thiểu **5 năm** (Luật Kế Toán 88/2015/QH13) | Archive thêm 5 năm |
| Email/SMS log | 2 năm | Xóa |
| Call recording | 1 năm | Xóa |
| Audit log | 3 năm | Archive |
| Consent record | **Vô thời hạn** (bằng chứng pháp lý) | Không xóa |

### 7.2 Anonymize Lead (Cold >6 Tháng)

Xóa: họ tên, SĐT, email, địa chỉ, CMND/CCCD. Giữ: nguồn, ngày tạo, channel, tag, lead score. Gán ID: `ANON_XXXXX`. Log: "Anonymized — lead cold >6 tháng".

### 7.3 Archive Customer (Ngừng >12 Tháng)

Chuyển `active → archived`. PII mã hóa giữ nguyên. Thu hồi quyền agent (trừ NguyenPhuoc). Chỉ truy cập lại khi: customer quay lại hoặc yêu cầu pháp lý.

---

## Phần 8: Quy Trình Access Request

### 8.1 Sơ Đồ

```
Agent gửi request → NguyenPhuoc xác minh (need-to-know?) → APPROVE/DENY → Cấp quyền + ghi log
```

### 8.2 Mẫu Request

Agent gửi: tên agent, loại dữ liệu (PII/Behavioral/Financial/Internal), phạm vi, quyền (R/W/EXPORT/DELETE), lý do, thời hạn (tạm thời/vĩnh viễn).

### 8.3 Tiêu Chí Xét Duyệt

1. Need-to-know: Công việc có THỰC SỰ cần?
2. Least privilege: Có cách ít xâm phạm hơn? (aggregate thay vì raw)
3. Proportionality: Lợi ích kinh doanh vs rủi ro?
4. Compliance: Có vi phạm NĐ 13/2023?

### 8.4 Thời Gian Xử Lý

| Mức độ | Thời gian |
|--------|----------|
| Khẩn cấp (sales đang chốt) | ≤ 30 phút |
| Bình thường | ≤ 4 giờ (giờ hành chính) |
| Định kỳ (review quyền) | Theo lịch quý |

---

## Phần 9: Tích Hợp & Checklist

### 9.1 Input/Output

| Input | Mô tả |
|-------|-------|
| data_asset | Tài sản dữ liệu cần quản trị |
| access_request | Yêu cầu truy cập từ agent |
| compliance_requirement | Yêu cầu tuân thủ mới/cập nhật |

| Output | Mô tả |
|--------|-------|
| governance_policy | Chính sách quản trị được áp dụng |
| access_decision | Quyết định APPROVE/DENY + lý do |
| compliance_report | Báo cáo tuân thủ định kỳ/đột xuất |

### 9.2 Công Cụ & Skill Liên Quan

**Công cụ:** EspoCRM (CRM, phân quyền, audit log), File (SOP, chính sách bảo mật, DPA template).

**Skill liên quan:** `content-compliance` (kiểm tra compliance nội dung), `vietnam-market-localization` (hiểu biết khách hàng), `hormozi-value-equation` (định giá — cần dữ liệu sạch).

### 9.3 Checklist Định Kỳ

| Tần suất | Công việc |
|----------|----------|
| Hàng ngày | Kiểm tra alert bất thường audit log |
| Hàng tuần | Chạy dedup, review log PII/Financial, xử lý yêu cầu xóa |
| Hàng tháng | Xóa lead >24 tháng, anonymize lead >6 tháng, chuẩn hóa SĐT/email |
| Hàng quý | Review thu hồi quyền, báo cáo audit, cập nhật consent form |
| Hàng năm | Archive customer >12 tháng, archive transaction >5 năm, pen-test |

---

*Phiên bản 1.0.0-dev — đang trong giai đoạn phát triển và thử nghiệm.*

*Dựa trên OpenDataology/Data-governance (Apache-2.0) và marketingskills/revops (MIT).*

*Skill được duy trì bởi NguyenPhuoc (Data Governance Lead) dưới sự giám sát của LinhAn (Compliance Manager).*
