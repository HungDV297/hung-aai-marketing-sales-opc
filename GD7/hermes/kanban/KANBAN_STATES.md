# KANBAN STATES — Hệ thống trạng thái công việc

> **Phiên bản:** 1.0  
> **Ngày tạo:** 18/06/2026  
> **EspoCRM Entity:** `KanbanStatus` — Staging Object ID: `63a9f0e2b8c7d4f5e6a1b2c3`

---

## Danh sách trạng thái

| #  | State           | Mô tả                                                                                                                          | Hành động tiếp theo                                                                 |
|----|-----------------|--------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| 1  | **BACKLOG**     | Công việc đã được ghi nhận, chưa được ưu tiên hoặc lên lịch. Ý tưởng mới, yêu cầu từ chiến dịch, hoặc task tồn đọng.          | Review và đưa vào READY nếu có đủ thông tin + tài nguyên.                           |
| 2  | **READY**       | Công việc đã được xác nhận, đủ input, sẵn sàng để nhận. Owner đã được chỉ định.                                                | Agent nhận task → chuyển IN_PROGRESS.                                               |
| 3  | **IN_PROGRESS** | Agent đang thực thi. Code, content, hoặc data đang được xử lý.                                                                | Hoàn thành → chuyển REVIEW. Phát hiện vấn đề → chuyển BLOCKED.                      |
| 4  | **WAITING_INPUT** | Đang chờ input từ agent khác, khách hàng, hoặc nguồn dữ liệu bên ngoài. Task tạm dừng.                                        | Nhận đủ input → chuyển IN_PROGRESS.                                                 |
| 5  | **WAITING_APPROVAL** | Đang chờ phê duyệt từ LinhAn, Hùng, hoặc người có thẩm quyền.                                                             | Được duyệt → chuyển IN_PROGRESS hoặc DONE. Từ chối → chuyển BACKLOG kèm lý do.      |
| 6  | **BLOCKED**     | Có vấn đề không thể tiếp tục: thiếu quyền, lỗi kỹ thuật, conflict, phụ thuộc chưa sẵn sàng.                                    | Ghi rõ lý do block trong comment. Escalate lên LinhAn nếu cần.                      |
| 7  | **REVIEW**      | Đang được review chất lượng. Content review, code review, data validation.                                                     | Pass → chuyển DONE. Fail → chuyển IN_PROGRESS kèm feedback.                         |
| 8  | **DONE**        | Hoàn thành. Output đã được giao, audit log đã ghi, handoff đã thực hiện (nếu có).                                             | Đóng task hoặc chuyển handoff.                                                      |
| 9  | **FAILED**      | Task thất bại sau nhiều lần thử. Đã ghi incident và RCA.                                                                      | Lưu vào audit log. Chuyển ARCHIVED sau 30 ngày.                                     |
| 10 | **ARCHIVED**    | Lưu trữ. Task cũ, đã đóng, không còn active. Giữ lại để tra cứu.                                                              | Chỉ đọc. Không thay đổi trạng thái.                                                |

---

## Quy tắc chuyển trạng thái

```
BACKLOG → READY (đủ điều kiện)
READY → IN_PROGRESS (agent nhận task)
IN_PROGRESS → WAITING_INPUT (cần thêm dữ liệu)
IN_PROGRESS → WAITING_APPROVAL (cần phê duyệt)
IN_PROGRESS → BLOCKED (gặp vấn đề)
IN_PROGRESS → REVIEW (hoàn thành, chờ review)
WAITING_INPUT → IN_PROGRESS (đã có input)
WAITING_APPROVAL → IN_PROGRESS (đã duyệt, tiếp tục)
WAITING_APPROVAL → BACKLOG (từ chối, quay lại)
BLOCKED → IN_PROGRESS (đã gỡ block)
REVIEW → IN_PROGRESS (không pass, sửa lại)
REVIEW → DONE (pass)
DONE → ARCHIVED (sau 30 ngày)
FAILED → ARCHIVED (sau 30 ngày)
```

## Audit Log yêu cầu

Mỗi lần chuyển trạng thái PHẢI ghi:
- `timestamp`, `agent_id`, `task_id`, `campaign_id`
- `from_state`, `to_state`, `reason`
- `espo_object_id`, `espo_object_type`
