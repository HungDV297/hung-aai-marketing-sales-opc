# KNOWLEDGE VERSION POLICY — Hùng AAI
# Quản lý phiên bản knowledge base
# Tham chiếu: XayDungPhongMarketingSalse_OPC_GD5.md §7, §8
# knowledge_id: OPS-002
# Version: 1.0.0-dev
# status: DRAFT
# owner: LinhAn
# approved_by: Hùng AAI

---

## Mục lục

1. [Mục đích & Phạm vi](#1-mục-đích--phạm-vi)
2. [Quy tắc Versioning (SemVer)](#2-quy-tắc-versioning-semver)
3. [Lifecycle Knowledge](#3-lifecycle-knowledge)
4. [Quy trình Review & Phê duyệt](#4-quy-trình-review--phê-duyệt)
5. [Phân quyền Approve](#5-phân-quyền-approve)
6. [Tần suất Review](#6-tần-suất-review)
7. [Xử lý Conflict giữa các Version](#7-xử-lý-conflict-giữa-các-version)
8. [Branching & Merging](#8-branching--merging)
9. [Changelog & Audit Trail](#9-changelog--audit-trail)
10. [Xử lý Exception](#10-xử-lý-exception)

---

## 1. Mục đích & Phạm vi

### 1.1 Mục đích

Chính sách này định nghĩa cách thức quản lý phiên bản (versioning) cho toàn bộ knowledge base của Hùng AAI, đảm bảo:

- **Nhất quán**: Mọi knowledge item đều có version rõ ràng, trạng thái xác định.
- **Truy xuất**: Có thể tra cứu lịch sử thay đổi và khôi phục version cũ khi cần.
- **Trách nhiệm**: Ai đã thay đổi gì, khi nào, ai phê duyệt — được ghi lại đầy đủ.
- **Tin cậy**: Agent chỉ dùng knowledge đã APPROVED, tránh thông tin chưa được kiểm duyệt.

### 1.2 Phạm vi áp dụng

Chính sách này áp dụng cho **tất cả knowledge items** trong registry, bao gồm:

| Domain | Ví dụ |
|--------|-------|
| brand | Hồ sơ Hùng AAI, Brand Voice, Định vị |
| owner-profile | Owner Profile |
| products | Product Catalog, Pricing Table |
| personas | Customer Personas |
| customer-journeys | Customer Journey Map |
| case-studies | Case Studies |
| compliance | Compliance Rules, Ethical Selling |
| faq | FAQ Database |
| glossary | Glossary |
| operations | Operations Guide, Version Policy (chính file này) |

### 1.3 Loại trừ

Các tài liệu sau **không** thuộc phạm vi chính sách này:

- File nháp cá nhân (trong thư mục `drafts/` hoặc `working/`)
- Tài liệu tham khảo từ bên ngoài (lưu trong `references/`)
- Email, chat nội bộ
- Mã nguồn (EA, code mẫu) — có versioning riêng

---

## 2. Quy tắc Versioning (SemVer)

### 2.1 Định dạng

Tất cả knowledge items sử dụng **Semantic Versioning 2.0.0** với format:

```
MAJOR.MINOR.PATCH[-prerelease]
```

| Phần | Ý nghĩa | Khi nào tăng |
|------|---------|-------------|
| **MAJOR** | Thay đổi lớn, phá vỡ tương thích | Cấu trúc lại, thay đổi chiến lược, xóa nội dung cốt lõi |
| **MINOR** | Thêm nội dung mới, không phá vỡ | Thêm FAQ mới, thêm sản phẩm, thêm quy tắc |
| **PATCH** | Sửa lỗi, cập nhật nhỏ | Sửa typo, cập nhật link, cập nhật giá (trong cùng đợt) |
| **-prerelease** | Phiên bản chưa chính thức | `-dev` (đang soạn), `-rc.1` (release candidate) |

### 2.2 Version Number so với Status

Version number và status độc lập — bạn có thể tăng version trong khi vẫn ở DRAFT.

| Ví dụ | Giải thích |
|-------|-----------|
| `1.0.0-dev` | DRAFT — phiên bản đầu tiên đang soạn |
| `1.0.0` | APPROVED — phiên bản chính thức đầu tiên |
| `1.1.0-dev` | DRAFT — đang thêm nội dung MINOR mới |
| `1.1.0-rc.1` | REVIEW — release candidate 1 cho phiên bản 1.1 |
| `2.0.0-dev` | DRAFT — đang thay đổi MAJOR |

### 2.3 Đặt version cho phiên bản đầu tiên

- Knowledge mới luôn bắt đầu tại `1.0.0-dev`
- Không có version `0.x.x` — mọi kiến thức đều được coi là đã có nền tảng
- Status mặc định: `DRAFT`

### 2.4 Khi nào cần tăng MAJOR

Các trường hợp bắt buộc tăng MAJOR:

1. **Thay đổi cấu trúc khung** (schema, định dạng file)
2. **Xóa nội dung đã APPROVED** (không chỉ sửa)
3. **Thay đổi chiến lược kinh doanh** (định vị, giá cơ bản)
4. **Thay đổi quy tắc compliance**
5. **Thay đổi cấu trúc câu hỏi FAQ** (đổi ID, đổi nhóm)

### 2.5 Khi nào cần tăng MINOR

1. **Thêm knowledge item mới** trong cùng domain
2. **Thêm FAQ mới** (trong nhóm hiện có hoặc nhóm mới)
3. **Thêm sản phẩm mới** vào catalog
4. **Thêm persona mới**
5. **Thêm case study mới**
6. **Thêm quy tắc compliance mới**

### 2.6 Khi nào cần tăng PATCH

1. **Sửa lỗi chính tả, ngữ pháp**
2. **Cập nhật link, thông tin liên hệ**
3. **Cập nhật giá** (trong cùng đợt — nếu thay đổi giá toàn diện thì là MINOR)
4. **Cập nhật ngày tháng** (review_due, created_at)
5. **Thêm ví dụ minh họa** (không thay đổi nội dung chính)
6. **Sửa lỗi formatting**

### 2.7 Pre-release suffixes

| Suffix | Ý nghĩa | Dùng khi |
|--------|---------|----------|
| `-dev` | Đang phát triển | Người owner đang soạn thảo, chưa gửi review |
| `-rc.1` | Release Candidate 1 | Gửi review lần 1 |
| `-rc.2` | Release Candidate 2 | Sửa sau review, gửi lại |
| `-alpha` | Thử nghiệm nội bộ | Cần test trước khi review chính thức |

---

## 3. Lifecycle Knowledge

### 3.1 Sơ đồ lifecycle

```
     ┌──────────┐
     │  DRAFT   │ ◄──── Soạn thảo / chỉnh sửa
     └────┬─────┘
          │ Gửi review
          ▼
     ┌──────────┐
     │  REVIEW  │ ◄──── Đánh giá, góp ý
     └────┬─────┘
     ┌────┴─────┐
     │          │
     ▼          ▼
  ┌────────┐ ┌──────────┐
  │APPROVED│ │ Quay lại │──► DRAFT (sửa theo góp ý)
  └───┬────┘ │ DRAFT    │
      │     └──────────┘
      │
      ▼
  ┌────────────┐
  │ DEPRECATED │ ◄──── Không còn được dùng
  └─────┬──────┘
        │
        ▼
  ┌──────────┐
  │ ARCHIVED │ ◄──── Lưu trữ lịch sử
  └──────────┘
```

### 3.2 Chi tiết từng trạng thái

#### DRAFT

| Thuộc tính | Mô tả |
|------------|-------|
| **Ai được phép** | Owner của knowledge item |
| **Agent có dùng được không?** | ❌ KHÔNG — agent chỉ trả lời từ knowledge APPROVED |
| **Thời gian tối đa** | 14 ngày (nếu quá, cần gia hạn từ LinhAn) |
| **Hành động khi hết hạn** | Tự động đóng băng (frozen) — cần LinhAn mở lại |
| **Yêu cầu** | Phải có `status: DRAFT` trong metadata header |

#### REVIEW

| Thuộc tính | Mô tả |
|------------|-------|
| **Ai được phép** | Owner gửi; Reviewer (Hùng AAI / LinhAn) đánh giá |
| **Trigger** | Owner gửi yêu cầu review với version number mới |
| **Thời gian tối đa** | 7 ngày cho reviewer phản hồi |
| **Template** | Phải kèm summary: "Thay đổi gì, tại sao, ảnh hưởng gì" |
| **Kết quả** | APPROVED (chấp nhận) hoặc trả về DRAFT (cần sửa) |

#### APPROVED

| Thuộc tính | Mô tả |
|------------|-------|
| **Ai được phép** | Chỉ người có quyền approve (xem §5 Phân quyền) |
| **Agent có dùng được không?** | ✅ CÓ — đây là nguồn chính thức cho agent |
| **Hiệu lực** | Có hiệu lực ngay sau khi được approve |
| **Version** | Bỏ suffix prerelease (ví dụ: `1.0.0`) |
| **Ghi nhận** | Ghi lại `approved_by` và `approved_at` trong registry |

#### DEPRECATED

| Thuộc tính | Mô tả |
|------------|-------|
| **Ai được phép** | Hùng AAI hoặc LinhAn |
| **Trigger** | Có version mới thay thế, hoặc nội dung không còn đúng |
| **Agent có dùng được không?** | ❌ KHÔNG — nhưng agent có thể tham khảo nếu không có thay thế |
| **Tác động** | Đánh dấu `status: DEPRECATED`, ghi `superseded_by: <new-id>` |
| **Thời gian** | 90 ngày trước khi chuyển ARCHIVED |

#### ARCHIVED

| Thuộc tính | Mô tả |
|------------|-------|
| **Ai được phép** | LinhAn |
| **Trigger** | Hết thời gian DEPRECATED hoặc quyết định lưu trữ |
| **Agent có dùng được không?** | ❌ KHÔNG — hoàn toàn không được dùng |
| **Lưu trữ** | Chuyển vào thư mục `registry/archived/` |
| **Khôi phục** | Có thể khôi phục nếu LinhAn yêu cầu (tạo version mới dạng DRAFT) |

### 3.3 Quy tắc chuyển tiếp

| Từ | Đến | Điều kiện |
|----|-----|-----------|
| DRAFT | REVIEW | Owner gửi → reviewer nhận |
| REVIEW | APPROVED | Reviewer approve |
| REVIEW | DRAFT | Reviewer yêu cầu sửa |
| APPROVED | DEPRECATED | Có version mới hơn thay thế |
| APPROVED | DRAFT | Phát hiện lỗi nghiêm trọng (cần LinhAn) |
| DEPRECATED | ARCHIVED | Sau 90 ngày tự động |
| DEPRECATED | APPROVED | Hủy deprecated (cần LinhAn + Hùng AAI) |
| ARCHIVED | DRAFT | LinhAn yêu cầu phục hồi |
| DRAFT (frozen) | DRAFT | LinhAn mở lại |

---

## 4. Quy trình Review & Phê duyệt

### 4.1 Quy trình chuẩn (Standard Review)

```
Bước 1: SOẠN THẢO
─────────────────
- Owner tạo/sửa knowledge item
- Tăng version number theo SemVer (§2)
- Cập nhật status → DRAFT
- Thời gian: tối đa 14 ngày


Bước 2: GỬI REVIEW
──────────────────
- Owner chuyển status → REVIEW
- Version: tăng prerelease thành -rc.1
- Gửi kèm: (a) summary thay đổi, (b) lý do, (c) ảnh hưởng
- Gửi qua channel: Google Docs hoặc trực tiếp trên file
- Deadline cho reviewer: 7 ngày


Bước 3: ĐÁNH GIÁ
────────────────
Reviewer kiểm tra các tiêu chí:

│ Tiêu chí                  │ Mô tả                                  │
│--------------------------|----------------------------------------│
│ Accuracy                 │ Thông tin đúng, cập nhật               │
│ Consistency              │ Nhất quán với các knowledge khác       │
│ Compliance               │ Tuân thủ compliance và ethical selling │
│ Completeness             │ Đầy đủ, không thiếu nội dung chính      │
│ Clarity                  │ Rõ ràng, dễ hiểu cho agent             │
│ Brand Voice              │ Phù hợp brand voice Hùng AAI           │
│ Formatting               │ Đúng format markdown/registry           │

Kết quả:
- ✅ APPROVED → chuyển sang Bước 4
- ❌ Cần sửa → ghi rõ lý do, trả về DRAFT
- ⏸️ Cần thêm thông tin → ghi rõ cần thêm gì


Bước 4: PHÊ DUYỆT
─────────────────
- Reviewer set status → APPROVED
- Version: bỏ -rc.x suffix (ví dụ: 1.1.0)
- Ghi approved_by, approved_at
- Cập nhật KNOWLEDGE_MASTER_REGISTRY.yaml
- Gửi thông báo cho tất cả agent (qua channel)
```

### 4.2 Quy trình nhanh (Fast Track)

Cho các thay đổi **PATCH-level** (sửa typo, link, ngày tháng):

```
Bước 1: Ghi rõ [FAST TRACK] trong commit/note
Bước 2: Owner tự review và chuyển APPROVED
Bước 3: Báo LinhAn trong vòng 24h
Bước 4: LinhAn có quyền rollback trong 48h

Giới hạn: Tối đa 3 fast track / tháng / knowledge item
```

### 4.3 Quy trình khẩn (Emergency)

Cho các thay đổi cần áp dụng ngay (lỗi nghiêm trọng, ảnh hưởng compliance):

```
Bước 1: Owner (hoặc bất kỳ ai) báo LinhAn + Hùng AAI
Bước 2: Hùng AAI approve nhanh qua Zalo/Telegram
Bước 3: LinhAn cập nhật ngay, ghi [EMERGENCY] + lý do
Bước 4: Trong vòng 24h, thực hiện review đầy đủ
Bước 5: Nếu review thất bại, rollback và ghi nhận
```

### 4.4 Danh sách kiểm tra (Checklist) khi gửi review

Owner cần tự kiểm tra trước khi gửi:

- [ ] Đã tăng version đúng SemVer?
- [ ] Đã cập nhật status → REVIEW?
- [ ] Đã cập nhật `review_due`?
- [ ] Đã viết summary thay đổi?
- [ ] Không vi phạm compliance?
- [ ] Không có claim bị cấm?
- [ ] Formatting đúng Markdown?
- [ ] Link hoạt động?
- [ ] Không conflict với knowledge khác?

---

## 5. Phân quyền Approve

### 5.1 Ma trận quyền

| Role | Người | DRAFT | REVIEW | APPROVED | DEPRECATED | ARCHIVED |
|------|-------|-------|--------|----------|------------|----------|
| **Owner** | LinhAn (marketing-sales) | ✅ Tạo/Sửa | ✅ Gửi | ❌ | ❌ | ❌ |
| **Owner** | NguyenPhuoc (operations) | ✅ Tạo/Sửa | ✅ Gửi | ❌ | ❌ | ❌ |
| **Reviewer** | Hùng AAI | ❌ | ✅ Đánh giá | ✅ Approve | ✅ | ❌ |
| **Admin** | LinhAn | ✅ Mở frozen | ✅ Phối hợp | ✅ Approve | ✅ | ✅ |
| **Viewer** | Agent (AI) | 👁 Xem | 👁 Xem | ✅ Dùng | 👁 Tham khảo | ❌ |

### 5.2 Ai approve domain nào?

| Domain | Primary Approver | Secondary Approver | Ghi chú |
|--------|-----------------|-------------------|---------|
| brand | Hùng AAI | LinhAn | Thương hiệu cá nhân |
| owner-profile | Hùng AAI | — | Chỉ Hùng |
| products | Hùng AAI | LinhAn | Giá cần Hùng duyệt |
| personas | LinhAn | Hùng AAI | Dựa trên dữ liệu |
| customer-journeys | LinhAn | Hùng AAI | Quy trình bán hàng |
| case-studies | Hùng AAI | LinhAn | Cần xác thực |
| compliance | Hùng AAI | LinhAn | Quan trọng |
| faq | LinhAn | Hùng AAI | — |
| glossary | LinhAn | Hùng AAI | — |
| operations | LinhAn | — | Nội bộ |

### 5.3 Nguyên tắc 4 mắt (Four-Eyes Principle)

- Mọi thay đổi MINOR hoặc MAJOR cần ít nhất **2 người** kiểm tra
- Người approve **không được** là người duy nhất soạn thảo
- Ngoại lệ: Emergency (cần Hùng approve, review sau)

### 5.4 Conflict of Interest

- Không ai được approve knowledge item mà họ có **xung đột lợi ích cá nhân**
- Ví dụ: Nếu Hùng muốn thay đổi giá sản phẩm, LinhAn phải review độc lập

---

## 6. Tần suất Review

### 6.1 Review định kỳ

| Mức độ | Tần suất | Phạm vi | Ai thực hiện |
|--------|----------|---------|-------------|
| **Quarterly** | 3 tháng/lần | Toàn bộ knowledge base | LinhAn + Hùng AAI |
| **Monthly** | 1 tháng/lần | FAQ, Pricing, Compliance | LinhAn |
| **Weekly** | 1 tuần/lần | Knowledge items mới/chỉnh sửa | Owner tương ứng |
| **Ad-hoc** | Khi cần | Khi có sản phẩm/chính sách mới | LinhAn |

### 6.2 Lịch quarterly review

| Quý | Tháng | Nội dung |
|-----|-------|----------|
| Q1 | Tháng 3 | Review toàn bộ, cập nhật đầu năm |
| Q2 | Tháng 6 | Mid-year review, cập nhật sản phẩm |
| Q3 | Tháng 9 | Pre-Q4 review, chuẩn bị cuối năm |
| Q4 | Tháng 12 | Year-end review, tổng kết |

### 6.3 Trigger bất thường (cần review ngay)

1. **Có sản phẩm mới** → review product catalog, FAQ
2. **Thay đổi giá** → review pricing, FAQ
3. **Sự cố compliance** → review toàn bộ compliance + liên quan
4. **Phản hồi tiêu cực từ khách** → review FAQ, support scripts
5. **Agent trả lời sai** → review knowledge item liên quan
6. **Thay đổi luật pháp** → review compliance ngay lập tức

### 6.4 Hậu quả khi không review đúng hạn

| Vi phạm | Hậu quả |
|---------|----------|
| Quá hạn < 7 ngày | Nhắc nhở tự động |
| Quá hạn 7-30 ngày | Frozen — không cho agent dùng |
| Quá hạn > 30 ngày | Tự động DEPRECATED |
| Quá hạn > 90 ngày | Tự động ARCHIVED |

---

## 7. Xử lý Conflict giữa các Version

### 7.1 Các loại conflict

| Loại | Mô tả | Ví dụ |
|------|-------|-------|
| **Version A vs B** | Cùng knowledge_id, hai version khác nhau | FAQ-001 v1.0 vs v2.0 |
| **Cross-domain** | Hai knowledge khác domain nhưng mâu thuẫn | PROD-001 (giá) vs FAQ-001 (giá sai) |
| **Source conflict** | Hai nguồn tham chiếu khác nhau | Hùng nói một đằng, tài liệu cũ nói một nẻo |
| **Temporal conflict** | Version cũ vs version mới chưa được approve | Agent dùng v1.0 (APPROVED) nhưng v2.0 (REVIEW) có thông tin khác |

### 7.2 Quy tắc xử lý

#### Quy tắc chung

1. **Version APPROVED cao nhất luôn được ưu tiên**
2. **Không có chuyện "hai version cùng đúng"** — một trong hai phải sai hoặc deprecated
3. **Agent phải báo conflict** — không tự chọn version để trả lời

#### Conflict A vs B (cùng knowledge_id)

```
Bước 1: Phát hiện → ai đó (agent/owner/reviewer) báo conflict
Bước 2: So sánh version number và status:

│ Version  │ Status    │ Ưu tiên │
│----------|-----------|---------│
│ 2.0.0    │ APPROVED │ 🥇 Cao nhất │
│ 1.5.0    │ APPROVED │ 🥈 Thấp hơn │
│ 1.0.0    │ APPROVED │ 🥉 Thấp nhất │
│ 2.0.0-rc │ REVIEW   │ ❌ Không dùng │
│ 1.0.0    │ DEPRECATED│ ❌ Không dùng │

Nếu v1.0 và v2.0 đều APPROVED → v2.0 thắng (version cao hơn)
```

#### Conflict cross-domain

```
Bước 1: Xác định knowledge nào là "source of truth"
Bước 2: Check KNOWLEDGE_MASTER_REGISTRY.yaml — trường source_of_truth
Bước 3: Source of truth thắng
Bước 4: Knowledge còn lại cần cập nhật để align

Ví dụ: PROD-001 nói giá 9.9M, FAQ-001 nói 10.9M
→ PROD-001 là source of truth (source_of_truth: true)
→ FAQ-001 cần sửa
```

#### Conflict nguồn tham chiếu

```
Bước 1: Verify với Hùng AAI hoặc LinhAn
Bước 2: Nguồn từ Hùng AAI trực tiếp > nguồn gián tiếp
Bước 3: Nguồn mới (cập nhật gần đây) > nguồn cũ
Bước 4: Cập nhật supporting_source cho đúng
```

#### Temporal conflict (version cũ APPROVED vs version mới chưa APPROVED)

```
Agent luôn dùng version APPROVED cao nhất.
Version mới (dù đúng hơn) nếu chưa APPROVED thì KHÔNG ĐƯỢC dùng.

Ngoại lệ: Emergency — Hùng AAI approve nhanh, đưa vào khẩn cấp.
```

### 7.3 Quy trình giải quyết conflict chính thức

```
Bước 1: GHI NHẬN CONFLICT
─────────────────────────
- Người phát hiện ghi vào #conflict-log (Slack/Zalo/email)
- Định dạng: [CONFLICT] <knowledge_id> — <mô tả ngắn>
- Ví dụ: [CONFLICT] PROD-001 vs FAQ-001 — Giá MQL5 Basic khác nhau


Bước 2: PHÂN TÍCH
─────────────────
- Owner xác định nguyên nhân
- Check source of truth
- Xem lịch sử thay đổi
- Ghi lại trong ticket


Bước 3: QUYẾT ĐỊNH
─────────────────
- Conflict đơn giản: Owner quyết định, báo LinhAn
- Conflict phức tạp: Hùng AAI + LinhAn quyết định
- Ghi rõ: quyết định, lý do, version nào thắng


Bước 4: CẬP NHẬT
────────────────
- Sửa knowledge item thua cuộc
- Tăng version PATCH (hoặc MINOR nếu conflict lớn)
- Cập nhật registry


Bước 5: THÔNG BÁO
────────────────
- Gửi thông báo cho tất cả agent
- Cập nhật trong change log
```

### 7.4 Escalation matrix

| Mức độ | Ai giải quyết | Thời gian |
|--------|--------------|-----------|
| **Cấp 1** — Conflict đơn giản | Owner | 24h |
| **Cấp 2** — Cross-domain | LinhAn | 48h |
| **Cấp 3** — Compliance/pháp lý | Hùng AAI + LinhAn | 72h |
| **Cấp 4** — Không đồng thuận | Hùng AAI quyết định cuối | 7 ngày |

---

## 8. Branching & Merging

### 8.1 Mô hình branching

Do knowledge base là file-based (Markdown + YAML), không dùng git branch phức tạp. Thay vào đó:

| Branch concept | File-based tương đương |
|---------------|----------------------|
| main / master | knowledge/registry/ (APPROVED items) |
| feature branch | knowledge/canonical/<domain>/ (DRAFT items) |
| release branch | -rc.x suffix trong version |
| hotfix/emergency | Emergency process (§4.3) |

### 8.2 Khi nào tạo "parallel version"

Cho phép tồn tại song song hai version:

1. **Version hiện tại** (APPROVED) — agent đang dùng
2. **Version mới** (DRAFT/REVIEW) — đang phát triển

Điều kiện:
- Version mới phải có version number cao hơn
- Status phải khác APPROVED
- Phải ghi rõ `supersedes` trong registry

### 8.3 Merging

Khi version mới được APPROVED:

```
1. Version mới: status → APPROVED, version bỏ -rc.x
2. Version cũ: status → DEPRECATED, ghi superseded_by
3. Registry: cập nhật cả hai
4. Agent: tự động chuyển sang dùng version mới
```

### 8.4 Rollback

Nếu version mới có lỗi sau khi APPROVED:

```
1. LinhAn quyết định rollback
2. Version mới: status → DEPRECATED (ghi lý do)
3. Version cũ: status → APPROVED (khôi phục)
4. Tăng PATCH trên version cũ (vd: 1.5.1)
5. Ghi rõ trong changelog
```

---

## 9. Changelog & Audit Trail

### 9.1 Yêu cầu changelog

Mỗi knowledge item phải có mục `# Changelog` ở cuối file, ghi lại:

| Thông tin | Bắt buộc? |
|-----------|-----------|
| Version | ✅ |
| Ngày | ✅ |
| Người thay đổi | ✅ |
| Mô tả thay đổi | ✅ |
| Lý do thay đổi | ✅ |
| Người approve | ✅ (khi APPROVED) |
| Link tham khảo | ❌ (nếu có) |

### 9.2 Định dạng changelog

```markdown
## Changelog

### 1.1.0 — 2026-07-15
- Thêm: FAQ mới cho nhóm AI Agent (AI-006 → AI-010)
- Sửa: Giá OPC Challenge từ 3.5M → 4M
- Sửa: Link tài liệu tham khảo LMS
- Người thay đổi: LinhAn
- Người approve: Hùng AAI
- Lý do: Cập nhật sản phẩm mới + điều chỉnh giá

### 1.0.1 — 2026-06-20
- Sửa: Typo ở FAQ-PROD-002
- Sửa: Link group Telegram
- Người thay đổi: VyVy
- Người approve: LinhAn (fast track)
- Lý do: Báo cáo lỗi từ support
```

### 9.3 Audit trail (registry-level)

KNOWLEDGE_MASTER_REGISTRY.yaml lưu:

```yaml
  - knowledge_id: "FAQ-001"
    version: "1.1.0"
    status: "APPROVED"
    owner: "LinhAn"
    approved_by: "Hùng AAI"
    created_at: "2026-06-18"
    updated_at: "2026-07-15"
    review_due: "2026-09-18"
    supersedes: "1.0.0"
    superseded_by: null
```

### 9.4 Lưu trữ lịch sử

- Version cũ được giữ nguyên (không xóa)
- Khi ARCHIVED: copy vào `registry/archived/<domain>/<id>_v<version>.md`
- Thời gian lưu trữ: tối thiểu 2 năm
- Sau 2 năm: có thể xóa nếu LinhAn/Hùng đồng ý

---

## 10. Xử lý Exception

### 10.1 Khi nào được phép exception?

Chỉ được phép exception trong các trường hợp:

1. **Emergency** (đã mô tả ở §4.3)
2. **Thay đổi nhỏ đến mức không cần review** — fast track (PATCH, §4.2)
3. **Hùng AAI yêu cầu trực tiếp** — phải ghi lại bằng văn bản
4. **Prototype/thử nghiệm** — tạo knowledge riêng với status EXPERIMENTAL

### 10.2 Quy trình xin exception

```
Bước 1: Ghi rõ lý do exception
Bước 2: LinhAn xem xét (hoặc Hùng AAI nếu khẩn)
Bước 3: Nếu đồng ý → thực hiện + ghi lại
Bước 4: Trong vòng 7 ngày → thực hiện review đầy đủ
Bước 5: Nếu review thất bại → rollback
```

### 10.3 Trạng thái EXPERIMENTAL

Cho các knowledge item thử nghiệm:

| Trường | Giá trị |
|--------|---------|
| status | EXPERIMENTAL |
| Version | `0.x.x-experimental` |
| Agent dùng? | ❌ — chỉ dùng khi được chỉ định cụ thể |
| Thời gian tối đa | 30 ngày |
| Sau 30 ngày | Chuyển DRAFT hoặc xóa |

### 10.4 Hậu quả vi phạm chính sách

| Vi phạm | Hậu quả |
|---------|----------|
| Agent dùng knowledge chưa APPROVED | Cảnh cáo + audit |
| Owner không review đúng hạn | Mất quyền owner (tạm thời) |
| Approve sai quy trình | Hủy bỏ approval |
| Cố tình đưa thông tin sai | Deprecate + kiểm điểm |
| Vi phạm compliance | Báo Hùng AAI xử lý ngay |

---

## Phụ lục

### A. Template metadata header

Mỗi knowledge item cần có header:

```markdown
# TÊN KNOWLEDGE
# Tham chiếu: <document reference>
# knowledge_id: <ID>
# version: <MAJOR.MINOR.PATCH[-prerelease]>
# status: <DRAFT|REVIEW|APPROVED|DEPRECATED|ARCHIVED>
```

### B. Template changelog entry

```markdown
### X.Y.Z — YYYY-MM-DD
- <Loại thay đổi>: <mô tả>
- Người thay đổi: <tên>
- Người approve: <tên>
- Lý do: <lý do>
```

### C. Conflict report template

```markdown
## CONFLICT REPORT
- **ID**: [CONFLICT-YYYYMMDD-NNN]
- **Phát hiện bởi**: <tên>
- **Ngày**: YYYY-MM-DD
- **Knowledge liên quan**: <id1> vs <id2>
- **Mô tả**: <mô tả>
- **Nguyên nhân**: <nguyên nhân>
- **Quyết định**: <ai thắng, version nào>
- **Lý do**: <lý do>
- **Người quyết định**: <tên>
- **Hành động**: <cập nhật gì>
```

### D. Quick Reference Card

| Tình huống | Hành động |
|-----------|-----------|
| Tạo knowledge mới | Version `1.0.0-dev`, status DRAFT |
| Sửa typo | Tăng PATCH, fast track |
| Thêm FAQ mới | Tăng MINOR, review thường |
| Thay đổi giá toàn diện | Tăng MINOR, review thường |
| Thay đổi chiến lược | Tăng MAJOR, review kỹ |
| Có conflict | Báo conflict, xác định source of truth |
| Cần approve | Gửi review → chờ phản hồi 7 ngày |
| Cần khẩn | Emergency process → Hùng approve |
| Knowledge cũ | DEPRECATED → 90 ngày → ARCHIVED |

---

## Changelog (chính sách này)

### 1.0.0-dev — 2026-06-18
- Tạo mới: Knowledge Version Policy hoàn chỉnh
- Người thay đổi: LinhAn
- Người approve: (chờ Hùng AAI)
- Lý do: Thiết lập quy tắc versioning cho toàn bộ knowledge base

---
