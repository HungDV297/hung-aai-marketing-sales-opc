# SKILL: support-triage

> **Khung phân loại và xử lý yêu cầu hỗ trợ khách hàng:**  
> Mức độ ưu tiên, quy trình escalation, SLA, và template phản hồi

---

## Metadata

| Trường          | Giá trị                                                                             |
|-----------------|-------------------------------------------------------------------------------------|
| **name**        | `support-triage`                                                                    |
| **description** | Khung phân loại và xử lý yêu cầu hỗ trợ khách hàng: mức độ ưu tiên, quy trình escalation, SLA, và template phản hồi |
| **version**     | `1.0.0-dev`                                                                         |
| **agent**       | `NguyenNga`                                                                         |
| **category**    | `CS` (Customer Success)                                                             |
| **author**      | NguyenNga                                                                           |
| **attribution** | Dựa trên [`citizenjosh/customer-success-skills`](https://github.com/citizenjosh/customer-success-skills) |
| **tools**       | `[espocrm]`                                                                         |
| **inputs**      | `[support_ticket, customer_profile, product]`                                       |
| **outputs**     | `[priority_score, solution_template, escalation_decision]`                          |

---

## 1. Triage là gì?

**Triage** (phân loại yêu cầu) là quy trình đánh giá và sắp xếp thứ tự ưu tiên các yêu cầu hỗ trợ khách hàng dựa trên hai yếu tố chính:

- **Mức độ khẩn cấp (Urgency):** Thời gian tác động — khách hàng đang bị ảnh hưởng ngay lập tức hay có thể chờ?
- **Mức độ tác động (Impact):** Phạm vi ảnh hưởng — một người dùng, một nhóm, hay toàn bộ doanh nghiệp?

Mục tiêu của triage là đảm bảo nguồn lực hỗ trợ được phân bổ đúng chỗ, đúng thời điểm:

- Không để các vấn đề nghiêm trọng bị trì hoãn vì các câu hỏi đơn giản.
- Đảm bảo khách hàng nhận được phản hồi phù hợp với mức độ ảnh hưởng thực tế.
- Giảm thiểu tổn thất doanh thu và tổn hại uy tín khi hệ thống gặp sự cố.
- Tạo ra quy trình nhất quán, có thể đo lường và cải tiến theo thời gian.

Triage là bước đầu tiên và quan trọng nhất trong vòng đời một ticket hỗ trợ. Một ticket được phân loại chính xác sẽ đi đúng hướng ngay từ đầu; một ticket bị phân loại sai có thể dẫn đến mất thời gian, mất khách hàng, hoặc cả hai.

---

## 2. Priority Levels (Mức độ ưu tiên)

### P0 — CRITICAL (Khẩn cấp tối đa)

| Tiêu chí        | Mô tả                                                     |
|-----------------|-----------------------------------------------------------|
| **Định nghĩa**  | Hệ thống ngừng hoạt động hoàn toàn, mất khả năng kiếm tiền |
| **Ví dụ**       | Elastic Administration (EA) không chạy, mất tiền; toàn bộ nền tảng sập |
| **Hành động**   | Phản hồi ngay lập tức, huy động toàn bộ đội ngũ           |
| **SLA phản hồi**| < 4 giờ làm việc                                          |
| **SLA xử lý**   | < 8 giờ làm việc                                          |
| **Escalation**  | Báo **LinhAn** ngay lập tức (bất kể giờ giấc)             |
| **Kênh**        | Hotline + Email khẩn + Slack @here                        |

**Dấu hiệu nhận biết P0:**
- API trả về 100% lỗi (5xx) cho mọi endpoint.
- Khách hàng không thể đăng nhập vào hệ thống.
- Giao dịch tài chính không thể thực hiện.
- Dữ liệu bị mất hoặc không thể truy xuất.
- Hệ thống chính (EA) không khả dụng, doanh thu bị ảnh hưởng.

### P1 — HIGH (Nghiêm trọng)

| Tiêu chí        | Mô tả                                                       |
|-----------------|-------------------------------------------------------------|
| **Định nghĩa**  | Lỗi nghiêm trọng ảnh hưởng đến một nhóm người dùng           |
| **Ví dụ**       | Lỗi tính năng core, mất dữ liệu một phần, không export được |
| **Hành động**   | Phản hồi nhanh, ưu tiên xử lý trong ngày                     |
| **SLA phản hồi**| < 24 giờ làm việc                                           |
| **SLA xử lý**   | < 48 giờ làm việc                                           |
| **Escalation**  | Báo **LinhAn** cuối ngày (daily report)                     |
| **Kênh**        | Email + Ticket hệ thống                                     |

**Dấu hiệu nhận biết P1:**
- Tính năng chính bị lỗi nhưng có workaround (giải pháp tạm thời).
- Một nhóm người dùng (vd: khách hàng Enterprise) bị ảnh hưởng.
- Dữ liệu sai hoặc không đồng bộ ở một module quan trọng.
- Không thể thực hiện workflow quan trọng (vd: không thể tạo báo cáo).
- Hiệu năng hệ thống giảm nghiêm trọng (>50%).

### P2 — MEDIUM (Trung bình)

| Tiêu chí        | Mô tả                                                           |
|-----------------|-----------------------------------------------------------------|
| **Định nghĩa**  | Yêu cầu hỗ trợ tính năng, thắc mắc sản phẩm                    |
| **Ví dụ**       | "Làm sao để cấu hình báo cáo?", "Tính năng X có hỗ trợ Y không?" |
| **Hành động**   | Phản hồi trong thời gian cho phép, xử lý theo lượt               |
| **SLA phản hồi**| < 48 giờ làm việc                                               |
| **SLA xử lý**   | < 5 ngày làm việc                                               |
| **Escalation**  | Tự xử lý — không cần escalate trừ khi quá hạn SLA               |
| **Kênh**        | Ticket hệ thống / Email                                          |

**Dấu hiệu nhận biết P2:**
- Yêu cầu hỗ trợ cách dùng tính năng không khẩn cấp.
- Báo cáo lỗi nhỏ, không ảnh hưởng đến luồng công việc chính.
- Đề xuất cải tiến tính năng.
- Câu hỏi về tích hợp hoặc cấu hình nâng cao.
- Yêu cầu tài liệu hoặc hướng dẫn sử dụng chi tiết.

### P3 — LOW (Thấp)

| Tiêu chí        | Mô tả                                                       |
|-----------------|-------------------------------------------------------------|
| **Định nghĩa**  | Hướng dẫn cơ bản, câu hỏi thông thường                      |
| **Ví dụ**       | "Mật khẩu bao nhiêu ký tự?", "Cách đổi tên hiển thị?"       |
| **Hành động**   | Phản hồi khi có thời gian rảnh, có thể dùng FAQ tự động      |
| **SLA phản hồi**| < 72 giờ làm việc                                           |
| **SLA xử lý**   | < 10 ngày làm việc                                          |
| **Escalation**  | Tự xử lý hoàn toàn                                          |
| **Kênh**        | Ticket / Chat / Self-service / FAQ                          |

**Dấu hiệu nhận biết P3:**
- Câu hỏi có câu trả lời trong tài liệu hướng dẫn hoặc FAQ.
- Yêu cầu reset mật khẩu hoặc thông tin tài khoản cơ bản.
- Hỏi về lịch sử thay đổi hoặc thông tin chung.
- Yêu cầu không ảnh hưởng đến hoạt động kinh doanh.

### Ma trận quyết định Priority

| Mức tác động ↓ / Khẩn cấp → | Cao (Urgent)          | Trung bình              | Thấp                   |
|----------------------------|-----------------------|-------------------------|------------------------|
| **Cao (Enterprise-wide)**  | **P0** — Sập hệ thống | **P1** — Lỗi module     | **P2** — Yêu cầu nâng cao |
| **Trung bình (Nhóm)**      | **P1** — Lỗi nhóm     | **P2** — Hỗ trợ nhóm    | **P3** — FAQ            |
| **Thấp (Cá nhân)**         | **P2** — SOS cá nhân  | **P3** — Hỏi đơn giản   | **P3** — Hướng dẫn cơ bản |

---

## 3. Quy trình xử lý (Workflow)

Quy trình xử lý ticket hỗ trợ gồm 4 bước chính, áp dụng cho mọi cấp độ ưu tiên:

```
Tiếp nhận → Phân loại → Giải quyết hoặc Escalate → Xác nhận đóng
```

### Bước 1: Tiếp nhận (Receive)

- Ticket được tạo từ nhiều kênh: Email, CRM (EspoCRM), Chat, Hotline.
- Ghi nhận đầy đủ thông tin: tên khách hàng, mô tả vấn đề, sản phẩm liên quan.
- Tự động gán số ticket (ticket_id) duy nhất trong hệ thống.
- Gửi email xác nhận tiếp nhận tới khách hàng.

**Input cần thu thập:**
- `support_ticket`: Nội dung yêu cầu, kênh gửi, thời gian gửi.
- `customer_profile`: Loại khách hàng (Basic / Premium / Enterprise), lịch sử ticket.
- `product`: Sản phẩm / module liên quan đến yêu cầu.

### Bước 2: Phân loại (Triage)

- Xác định mức độ **khẩn cấp** và **tác động** dựa trên mô tả.
- Áp dụng ma trận quyết định Priority để gán nhãn **P0 / P1 / P2 / P3**.
- Output: `priority_score` (0-3, với 0 là P0 khẩn nhất).
- Nếu thông tin không đủ → yêu cầu khách hàng bổ sung trước khi phân loại.

**Công cụ hỗ trợ:**
- EspoCRM: tra cứu lịch sử khách hàng, các ticket trước đó.
- customer-health-scoring: kiểm tra sức khỏe tài khoản khách hàng (nếu có tích hợp).

### Bước 3: Giải quyết hoặc Escalate

- **Giải quyết (Resolve):** Áp dụng solution template, hướng dẫn, hoặc kiến thức có sẵn.
  - Output: `solution_template` — template phản hồi phù hợp với từng loại ticket.
  
- **Escalate (Chuyển tiếp):** Khi vấn đề vượt quá thẩm quyền hoặc chuyên môn hiện tại.
  - Cập nhật `assigned_to` thành người / nhóm phù hợp.
  - Output: `escalation_decision` — quyết định escalate (có/không) + lý do.

**Nguyên tắc Escalate:**
- P0: Escalate ngay lập tức lên LinhAn.
- P1: Escalate nếu không giải quyết được trong 8 giờ; báo cáo LinhAn cuối ngày.
- P2: Tự xử lý — chỉ escalate khi quá hạn SLA.
- P3: Tự xử lý hoàn toàn — không escalate.

### Bước 4: Xác nhận đóng (Confirm & Close)

- Xác nhận với khách hàng rằng vấn đề đã được giải quyết.
- Yêu cầu khách hàng xác nhận (reply, survey, hoặc click "Đã giải quyết").
- Cập nhật trạng thái ticket thành `Closed` trong CRM.
- Ghi nhận `resolution_time` để tính toán SLA compliance.
- Nếu khách hàng không phản hồi trong 7 ngày → tự động đóng ticket.

---

## 4. SLA (Service Level Agreements)

### SLA Phản hồi (Response SLA)

Thời gian cam kết phản hồi đầu tiên kể từ khi ticket được tạo:

| Priority | Thời gian phản hồi | Ghi chú                        |
|----------|-------------------|---------------------------------|
| **P0**   | < 4 giờ           | 24/7 — kể cả ngoài giờ làm việc |
| **P1**   | < 24 giờ          | Trong giờ làm việc              |
| **P2**   | < 48 giờ          | Trong giờ làm việc              |
| **P3**   | < 72 giờ          | Trong giờ làm việc              |

### SLA Xử lý (Resolution SLA)

Thời gian cam kết giải quyết vấn đề:

| Priority | Thời gian xử lý | Ghi chú                         |
|----------|-----------------|----------------------------------|
| **P0**   | < 8 giờ         | Có workaround tạm thời trong 4h  |
| **P1**   | < 48 giờ        | Có workaround trong 24h          |
| **P2**   | < 5 ngày        | Giải quyết hoàn toàn             |
| **P3**   | < 10 ngày       | Có thể trả lời qua FAQ/Email     |

### Giờ làm việc (Business Hours)

- **Giờ làm việc chuẩn:** Thứ Hai – Thứ Sáu, 08:00 – 17:00 (UTC+7).
- **Ngoài giờ:** P0 vẫn được xử lý. P1–P3 chuyển sang xử lý đầu giờ làm việc tiếp theo.
- **Ngày lễ:** Chỉ xử lý P0 trong ngày lễ. Các ticket khác tạm hoãn.

### SLA Exception (Ngoại lệ)

- Ticket bị phân loại sai Priority: SLA được tính lại từ thời điểm phân loại lại.
- Khách hàng không cung cấp đủ thông tin: tạm dừng đồng hồ SLA chờ phản hồi.
- Bảo trì hệ thống đã thông báo trước: không tính vào SLA.

---

## 5. Escalation

### Sơ đồ Escalation tổng quát

```
                    ┌─────────────┐
                    │  Tiếp nhận   │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │   Phân loại  │
                    └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
         ┌────▼───┐  ┌────▼───┐  ┌────▼───┐
         │ P0     │  │ P1     │  │ P2/P3  │
         │ CRITICAL│  │ HIGH   │  │ LOW/MED│
         └────┬───┘  └────┬───┘  └────┬───┘
              │            │            │
         ┌────▼───┐  ┌────▼───┐  ┌────▼───┐
         │ Báo    │  │ Xử lý  │  │ Tự xử  │
         │ LinhAn │  │ trong  │  │ lý     │
         │ NGAY   │  │ ngày   │  │ hoàn   │
         │ LẬP TỨC│  │        │  │ toàn   │
         └────────┘  └────┬───┘  └────────┘
                          │
                    ┌─────▼──────┐
                    │ Báo LinhAn │
                    │ cuối ngày  │
                    └────────────┘
```

### Chi tiết Escalation

#### P0 — CRITICAL: Báo LinhAn ngay lập tức

**Khi nào escalate:**
- Ticket được phân loại hoặc tái phân loại là P0.
- Bất kỳ lúc nào trong ngày, kể cả 2h sáng hay ngày lễ.

**Cách escalate:**
1. Gọi điện trực tiếp cho **LinhAn** (hotline khẩn cấp).
2. Gửi Slack / Teams @LinhAn kèm ticket_id và mô tả vấn đề.
3. Gửi email khẩn với tiêu đề: `[P0 - URGENT] ticket_id - customer_name`.
4. Cập nhật trạng thái ticket: `priority=P0, status=Escalated, assigned_to=LinhAn`.
5. Trong CRM (EspoCRM), gắn thẻ `P0-CRITICAL` và `ESCALATED`.

**Sau khi escalate:**
- Tiếp tục theo dõi ticket cho đến khi có phản hồi từ LinhAn.
- Cập nhật khách hàng mỗi 30 phút nếu chưa có phản hồi.
- Ghi nhận escalation vào log.

#### P1 — HIGH: Báo LinhAn cuối ngày

**Khi nào escalate:**
- Ticket không thể giải quyết trong 8 giờ đầu.
- Cần quyết định từ cấp trên về hướng xử lý.
- Phát hiện vấn đề liên quan đến nhiều phòng ban.

**Cách escalate:**
1. Gửi report cuối ngày cho LinhAn (daily report).
2. Nội dung report: ticket_id, mô tả vấn đề, nguyên nhân, hướng xử lý dự kiến.
3. Cập nhật trạng thái: `priority=P1, status=Under-Review`.
4. Trong EspoCRM, gắn thẻ `P1-HIGH`.

**Sau khi escalate:**
- Chờ phản hồi từ LinhAn trong vòng 24 giờ.
- Tiếp tục tìm workaround trong khi chờ.
- Nếu quá 24 giờ không có phản hồi → escalate lại lên LinhAn.

#### P2 & P3 — MEDIUM / LOW: Tự xử lý

**Khi nào escalate:**
- **Không cần escalate** trong điều kiện bình thường.
- Chỉ escalate nếu ticket vượt quá SLA xử lý mà vẫn chưa giải quyết được.
- Hoặc phát hiện vấn đề thực sự nghiêm trọng hơn phân loại ban đầu.

**Cách escalate (nếu cần):**
1. Tái phân loại priority (P2 → P1, P3 → P2).
2. Nếu cần hỗ trợ kỹ thuật → chuyển đến nhóm Engineering.
3. Cập nhật `assigned_to` thành người phụ trách mới.

**Sau khi escalate:**
- Xử lý theo quy trình của priority mới.
- Ghi nhận lý do tái phân loại.

### Template Escalation Email

#### Mẫu email P0

```
Subject: [P0 - CRITICAL] Ticket #{ticket_id} - {customer_name}

Kính gửi LinhAn,

Ticket sau đây cần được xử lý khẩn cấp:

- Ticket ID: {ticket_id}
- Khách hàng: {customer_name} ({customer_level})
- Sản phẩm: {product}
- Mô tả: {issue_description}
- Thời gian tạo: {created_at}
- Tác động: Ảnh hưởng đến toàn bộ hệ thống / mất doanh thu

Hành động đã thực hiện:
- Đã liên hệ khách hàng xác nhận.
- Đã kiểm tra logs ban đầu: {initial_findings}

Yêu cầu: Cần quyết định hướng xử lý ngay lập tức.

Người escalate: {agent_name}
Thời gian escalate: {escalated_at}
```

#### Mẫu email P1 (cuối ngày)

```
Subject: [P1 - Daily Report] Ticket #{ticket_id} - {customer_name}

Kính gửi LinhAn,

Báo cáo cuối ngày về ticket cần theo dõi:

- Ticket ID: {ticket_id}
- Khách hàng: {customer_name}
- Vấn đề: {issue_summary}
- Tình trạng hiện tại: {current_status}
- Workaround (nếu có): {workaround}
- Nguyên nhân dự kiến: {root_cause}
- Hướng xử lý đề xuất: {proposed_solution}
- Thời gian dự kiến hoàn thành: {eta}

Người báo cáo: {agent_name}
```

---

## 6. Template phản hồi (Response Templates)

### Cấu trúc phản hồi chuẩn

Mọi phản hồi khách hàng phải bao gồm 4 phần sau:

1. **Xin chào** — Lời chào thân thiện, gọi tên khách hàng.
2. **Xác nhận tiếp nhận** — Xác nhận đã nhận được yêu cầu và hiểu vấn đề.
3. **Thời gian dự kiến** — Cam kết thời gian phản hồi / xử lý tiếp theo.
4. **Next steps** — Các bước tiếp theo: khách hàng cần làm gì, agent sẽ làm gì.

### Template P0 — Khẩn cấp

```
Chào anh/chị {customer_name},

Cảm ơn anh/chị đã thông báo. Chúng tôi đã nhận được báo cáo về sự cố {issue_summary}.

Chúng tôi xác nhận đây là vấn đề khẩn cấp (P0) và đang huy động toàn bộ đội ngũ kỹ thuật để xử lý. 
Đội ngũ của chúng tôi sẽ phản hồi chi tiết trong vòng 4 giờ tới.

**Các bước tiếp theo:**
1. Đội kỹ thuật sẽ bắt đầu kiểm tra ngay lập tức.
2. Chúng tôi sẽ cập nhật cho anh/chị mỗi 30 phút hoặc khi có tiến triển mới.
3. Nếu có thêm thông tin về sự cố, vui lòng reply email này.

Chúng tôi rất tiếc về sự bất tiện này và cam kết giải quyết sớm nhất có thể.

Trân trọng,
{agent_name}
{agent_title} | {team_name}
```

### Template P1 — Cao

```
Chào anh/chị {customer_name},

Cảm ơn anh/chị đã liên hệ. Chúng tôi đã nhận được báo cáo về vấn đề {issue_summary}.

Vấn đề này đang được đội ngũ hỗ trợ kỹ thuật ưu tiên xử lý. 
Chúng tôi dự kiến sẽ có phản hồi chi tiết trong vòng 24 giờ tới.

**Các bước tiếp theo:**
1. Đội ngũ kỹ thuật sẽ phân tích nguyên nhân.
2. Nếu có workaround, chúng tôi sẽ thông báo ngay.
3. Chúng tôi sẽ cập nhật tiến độ mỗi ngày cho đến khi vấn đề được giải quyết.

Vui lòng cung cấp thêm bất kỳ thông tin nào anh/chị cho là hữu ích (screenshot, log, video).

Trân trọng,
{agent_name}
{agent_title} | {team_name}
```

### Template P2 — Trung bình

```
Chào anh/chị {customer_name},

Cảm ơn anh/chị đã liên hệ với chúng tôi.

Chúng tôi đã nhận được yêu cầu của anh/chị về {issue_summary} và sẽ phản hồi chi tiết trong vòng 48 giờ tới.

**Các bước tiếp theo:**
1. Chúng tôi sẽ kiểm tra thông tin và tìm giải pháp phù hợp.
2. Nếu cần thêm thông tin, chúng tôi sẽ liên hệ với anh/chị.
3. Anh/chị có thể tham khảo tài liệu hướng dẫn tại {knowledge_base_link} trong thời gian chờ đợi.

Trân trọng,
{agent_name}
{agent_title} | {team_name}
```

### Template P3 — Thấp

```
Chào anh/chị {customer_name},

Cảm ơn anh/chị đã liên hệ.

Về câu hỏi của anh/chị liên quan đến {issue_summary}, chúng tôi xin phản hồi như sau:

{solution_content}

Nếu anh/chị cần hỗ trợ thêm, vui lòng tham khảo:
- FAQ: {faq_link}
- Hướng dẫn sử dụng: {guide_link}
- Hoặc reply email này để được hỗ trợ thêm.

Trân trọng,
{agent_name}
{agent_title} | {team_name}
```

### Template Xác nhận đóng (Close Confirmation)

```
Chào anh/chị {customer_name},

Chúng tôi xin xác nhận vấn đề {issue_summary} (Ticket #{ticket_id}) đã được giải quyết.

**Tóm tắt xử lý:**
- Nguyên nhân: {root_cause}
- Giải pháp: {resolution_description}
- Thời gian xử lý: {resolution_time}

Vui lòng xác nhận rằng vấn đề đã được giải quyết bằng cách reply "Đã xác nhận" hoặc click vào link sau: {confirmation_link}

Chúng tôi rất mong nhận được phản hồi của anh/chị để cải thiện chất lượng dịch vụ.

Trân trọng,
{agent_name}
{agent_title} | {team_name}
```

---

## 7. CRM Tracking (EspoCRM)

### Cấu trúc ticket trong CRM

Mỗi ticket trong EspoCRM cần có các trường sau:

| Trường CRM         | Kiểu dữ liệu | Mô tả                                    | Bắt buộc |
|--------------------|-------------|-------------------------------------------|----------|
| `ticket_id`        | String      | Mã ticket duy nhất, tự động sinh          | ✓        |
| `priority`         | Enum        | P0 / P1 / P2 / P3                        | ✓        |
| `status`           | Enum        | New / In-Progress / Escalated / Resolved / Closed | ✓ |
| `assigned_to`      | User/Team   | Người hoặc nhóm phụ trách                 | ✓        |
| `resolution_time`  | Duration    | Thời gian từ tạo đến đóng ticket          | -        |
| `customer_name`    | String      | Tên khách hàng                            | ✓        |
| `customer_level`   | Enum        | Basic / Premium / Enterprise              | ✓        |
| `product`          | String      | Sản phẩm / module liên quan              | ✓        |
| `issue_category`   | Enum        | Bug / Feature Request / Support / Other  | ✓        |
| `channel`          | Enum        | Email / Chat / Phone / Portal             | ✓        |
| `escalated`        | Boolean     | Đã escalate chưa?                         | -        |
| `escalated_to`     | String      | Người được escalate                       | -        |
| `sla_deadline`     | DateTime    | Hạn chót SLA                              | -        |
| `sla_breached`     | Boolean     | Vi phạm SLA?                              | -        |
| `tags`             | Tag[]       | Thẻ gán: P0-CRITICAL, ESCALATED, v.v.    | -        |
| `attachments`      | File[]      | File đính kèm từ khách hàng               | -        |
| `notes`            | Text        | Ghi chú nội bộ                            | -        |
| `created_at`       | DateTime    | Thời gian tạo ticket                      | ✓        |
| `updated_at`       | DateTime    | Thời gian cập nhật cuối                   | ✓        |
| `closed_at`        | DateTime    | Thời gian đóng ticket                     | -        |

### Automation Rules trong CRM

Các quy tắc tự động đề xuất:

1. **Auto-priority:** Dựa trên từ khóa trong mô tả → tự động gợi ý priority.
2. **SLA deadline:** Tự động tính `sla_deadline` = `created_at` + SLA response time.
3. **SLA breach flag:** Nếu `current_time > sla_deadline` và `status != Closed` → đánh dấu `sla_breached = true`.
4. **Escalation reminder:** Nếu P0 quá 2 giờ chưa được assigned → nhắc nhở.
5. **Auto-close:** Nếu P3 không có hoạt động trong 7 ngày → tự động đóng.
6. **Notification:** P0 — gửi notification đến tất cả agent online.
7. **Daily report:** Cuối ngày, tổng hợp các ticket P1 chưa đóng gửi LinhAn.

### View & Dashboard đề xuất

1. **Dashboard "Hot Queue":** Các ticket P0 và P1 chưa xử lý.
2. **Dashboard "SLA Watch":** Các ticket sắp vi phạm SLA hoặc đã vi phạm.
3. **Dashboard "My Tickets":** Ticket đang được gán cho agent hiện tại.
4. **Report "Monthly Triage":** Số lượng ticket theo priority, SLA compliance rate.
5. **Report "Agent Performance":** Resolution time trung bình theo agent, theo priority.

---

## 8. Checklist (Danh sách kiểm tra)

### Checklist tiếp nhận ticket

- [ ] Đã ghi nhận đầy đủ thông tin khách hàng: tên, email, số điện thoại?
- [ ] Đã ghi nhận mô tả vấn đề chi tiết (có screenshot / log kèm theo)?
- [ ] Đã xác định sản phẩm / module liên quan?
- [ ] Đã kiểm tra lịch sử ticket trước đây của khách hàng?
- [ ] Đã gửi email xác nhận tiếp nhận cho khách hàng?

### Checklist phân loại priority

- [ ] Đã xác định mức độ khẩn cấp (Urgency): cao / trung bình / thấp?
- [ ] Đã xác định mức độ tác động (Impact): toàn hệ thống / nhóm / cá nhân?
- [ ] Đã áp dụng ma trận quyết định để chọn priority?
- [ ] Priority có phù hợp với loại khách hàng (Enterprise → ưu tiên hơn)?
- [ ] Đã kiểm tra customer-health-score để xác nhận mức độ ảnh hưởng?

### Checklist xử lý ticket

- [ ] Đã chọn đúng template phản hồi cho priority tương ứng?
- [ ] Đã cá nhân hóa template (tên khách hàng, thông tin cụ thể)?
- [ ] Đã kiểm tra solution có sẵn trong knowledge base?
- [ ] Nếu cần escalate: đã thực hiện đúng quy trình escalation?
- [ ] Đã cập nhật trạng thái ticket trong CRM?

### Checklist SLA tracking

- [ ] Đã ghi nhận thời gian tạo ticket (`created_at`)?
- [ ] Đã tính SLA deadline dựa trên priority?
- [ ] Đã theo dõi thời gian còn lại trước SLA deadline?
- [ ] Nếu sắp quá hạn: đã thông báo cho người phụ trách?
- [ ] Nếu đã quá hạn: đã ghi nhận lý do và thông báo khách hàng?

### Checklist escalation

- [ ] P0: Đã báo LinhAn ngay lập tức (gọi điện + Slack + email)?
- [ ] P1: Đã báo LinhAn cuối ngày (daily report)?
- [ ] P2/P3: Có chắc chắn không cần escalate không?
- [ ] Đã cập nhật trạng thái escalated trong CRM?
- [ ] Đã ghi nhận người được escalate và thời gian escalate?
- [ ] Đã thông báo cho khách hàng về việc escalate?

### Checklist đóng ticket

- [ ] Đã xác nhận vấn đề được giải quyết với khách hàng?
- [ ] Đã ghi nhận `resolution_time`?
- [ ] Đã cập nhật `status = Closed`?
- [ ] Đã kiểm tra SLA compliance (có breach không)?
- [ ] Đã ghi nhận bài học kinh nghiệm (nếu có)?
- [ ] Đã cập nhật knowledge base nếu phát hiện giải pháp mới?

### Checklist cuối ngày

- [ ] Đã review tất cả ticket P0, P1 đang mở?
- [ ] Đã gửi daily report cho LinhAn về các P1 chưa đóng?
- [ ] Đã kiểm tra các ticket sắp quá hạn SLA?
- [ ] Đã plan công việc cho ngày hôm sau?

---

## 9. Tích hợp (Integrations)

### Input từ customer-health-scoring

Hệ thống `customer-health-scoring` cung cấp các dữ liệu đầu vào giúp hỗ trợ quyết định phân loại:

| Dữ liệu từ Health Scoring | Cách sử dụng trong Triage                           |
|---------------------------|-----------------------------------------------------|
| **Health Score** (0-100)  | Score thấp → ưu tiên cao hơn cho cùng loại vấn đề   |
| **Churn Risk** (Low/Med/High) | High risk → escalate sớm hơn để giữ chân khách hàng |
| **Usage Trend** (Up/Down/Flat) | Down trend → có thể tiềm ẩn vấn đề lớn hơn        |
| **CSM Owner**             | Liên hệ CSM phụ trách để có context đầy đủ          |
| **Last Interaction**      | Gần đây → tracking chặt hơn                         |
| **Open Tickets Count**    | Nhiều ticket mở → có thể cần escalation quản lý     |
| **NPS Score**             | Detractor → ưu tiên xử lý để cải thiện trải nghiệm  |

**Quy tắc tích hợp:**
- Nếu Health Score < 30 và ticket thuộc P1 → tự động đề xuất escalate lên P0 review.
- Nếu Churn Risk = High và ticket là P2 → ưu tiên xử lý ngang P1.
- Nếu Usage Trend = Down trong 30 ngày → kích hoạt cảnh báo cho CSM.

### Output cho escalation-management

Kết quả xử lý của `support-triage` được chuyển tiếp đến `escalation-management`:

| Output từ Triage           | Dữ liệu gửi đến Escalation Management               |
|---------------------------|-----------------------------------------------------|
| `priority_score`          | Số 0-3 xác định mức độ ưu tiên                      |
| `escalation_decision`     | Quyết định escalate (boolean) + lý do + người nhận   |
| `solution_template`       | Template phản hồi đã được áp dụng                    |
| `ticket_id`               | Mã ticket duy nhất để theo dõi                       |
| `customer_profile`        | Thông tin khách hàng (cấp độ, health score, v.v.)    |
| `resolution_time_est`     | Thời gian xử lý dự kiến                              |
| `escalation_path`         | Đường dẫn escalate: LinhAn / Engineering / CSM       |

**Luồng dữ liệu tổng thể:**

```
customer-health-scoring
         │
         ▼
support-triage (THIS SKILL)
         │
         ├── priority_score ──► CRM (EspoCRM)
         ├── solution_template ──► Agent response
         └── escalation_decision ──► escalation-management
                                            │
                                            ├── LinhAn (P0: ngay, P1: cuối ngày)
                                            ├── Engineering team (P1-P2 kỹ thuật)
                                            └── CSM (theo dõi customer health)
```

### Tích hợp với EspoCRM

Skill này sử dụng EspoCRM làm hệ thống quản lý ticket chính:

- **Tra cứu:** Lấy thông tin khách hàng, lịch sử ticket, sản phẩm.
- **Ghi nhận:** Tạo / cập nhật ticket với các trường đã định nghĩa.
- **Báo cáo:** Xuất dữ liệu SLA compliance, resolution time.
- **Notification:** Gửi thông báo khi ticket được tạo / escalate / đóng.

### Tích hợp với các skill khác

- **customer-onboarding:** Nhận context về khách hàng mới để ưu tiên hỗ trợ.
- **customer-feedback:** Gửi survey sau khi đóng ticket để đo satisfaction.
- **knowledge-base:** Tra cứu giải pháp có sẵn, cập nhật giải pháp mới.
- **escalation-management:** Nhận escalation decision và thực hiện escalate.

---

## Phụ lục

### A. Các thuật ngữ viết tắt

| Viết tắt | Ý nghĩa                                    |
|----------|--------------------------------------------|
| CRM      | Customer Relationship Management           |
| CS       | Customer Success / Customer Service        |
| CSM      | Customer Success Manager                   |
| EA       | Elastic Administration (hệ thống quản trị)  |
| Esc      | Escalation                                 |
| NPS      | Net Promoter Score                         |
| P0-P3    | Priority 0 đến Priority 3                  |
| SLA      | Service Level Agreement                    |
| Ticket   | Yêu cầu hỗ trợ được ghi nhận trong hệ thống |
| Triage   | Phân loại yêu cầu                          |

### B. Lịch sử thay đổi

| Phiên bản   | Ngày       | Người sửa   | Mô tả thay đổi                          |
|-------------|------------|-------------|------------------------------------------|
| 1.0.0-dev   | 2026-06-18 | NguyenNga   | Khởi tạo skill từ citizenjosh/customer-success-skills |

### C. Liên kết hữu ích

- [citizenjosh/customer-success-skills (Original)](https://github.com/citizenjosh/customer-success-skills)
- [EspoCRM Documentation](https://docs.espocrm.com/)
- [Internal Wiki: Quy trình hỗ trợ khách hàng](https://wiki.internal.company.vn/cs-process)
- [Knowledge Base Portal](https://support.company.vn/kb)

---

© 2026 NguyenNga — Phòng Marketing & Sales, Team LinhAn.  
*Skill được customize từ citizenjosh/customer-success-skills theo giấy phép MIT.*
