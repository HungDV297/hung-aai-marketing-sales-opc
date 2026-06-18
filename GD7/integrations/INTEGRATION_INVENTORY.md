# Integration Inventory — Danh sách tích hợp hiện có

## Tổng quan

Danh sách các hệ thống và dịch vụ đã được tích hợp với EspoCRM.

---

## 1. MCP Server (GD5)

| Trường         | Giá trị                          |
|----------------|----------------------------------|
| **Tên**        | EspoCRM MCP Minimal Server       |
| **Phiên bản**  | v1.0.0                           |
| **Giao thức**  | MCP (Model Context Protocol)     |
| **Transport**  | stdio / HTTP (cấu hình được)     |
| **Port**       | 8085 (HTTP mode)                 |
| **Trạng thái** | ✅ Đang hoạt động                 |
| **Mô tả**      | Cho phép AI agent tương tác với EspoCRM qua MCP |
| **Tài liệu**   | `tools/espocrm-mcp-minimal/`     |

---

## 2. EspoCRM API

| Trường         | Giá trị                          |
|----------------|----------------------------------|
| **Tên**        | EspoCRM REST API                 |
| **Phiên bản**  | v1 (EspoCRM 7.3+)                |
| **Giao thức**  | REST (JSON)                      |
| **Port**       | 8082                             |
| **Auth**       | API Key (Bearer token)           |
| **Trạng thái** | ✅ Đang hoạt động                 |
| **Mô tả**      | CRM core API, quản lý lead, opportunity, account |

---

## 3. PostgreSQL Database

| Trường         | Giá trị                          |
|----------------|----------------------------------|
| **Tên**        | EspoCRM Database                 |
| **Phiên bản**  | PostgreSQL 16                    |
| **Port**       | 5432                             |
| **Database**   | `espocrm` (production), `espocrm_staging` (staging) |
| **Trạng thái** | ✅ Đang hoạt động                 |
| **Backup**     | Daily backup tại `/backups/postgres/` |

---

## 4. Staging Environment

| Trường         | Giá trị                          |
|----------------|----------------------------------|
| **Tên**        | EspoCRM Staging                  |
| **URL**        | `http://staging.espocrm.local:8082` |
| **Database**   | `espocrm_staging` — replica của production |
| **Trạng thái** | ✅ Đang hoạt động                 |
| **Mô tả**      | Môi trường kiểm thử biệt lập, không ảnh hưởng production |

---

## 5. Monitoring Stack

| Thành phần     | Công nghệ         | Trạng thái | Ghi chú              |
|----------------|-------------------|------------|----------------------|
| Health checks  | Custom scripts    | ✅         | `monitoring/`        |
| Alerting       | Slack + Email     | ⚠️ Đang xây dựng | Cần cấu hình webhook |
| Dashboard      | Grafana           | 📋 Kế hoạch | Spec tại `STAGING_DASHBOARD_SPEC.md` |
| Audit log      | JSON Lines file   | ✅         | `/var/log/espocrm-mcp/audit.log` |

---

## 6. Tích hợp dự kiến (Roadmap)

| Hệ thống         | Mục đích                              | Ưu tiên | Dự kiến |
|------------------|---------------------------------------|---------|---------|
| Google Ads API   | Đồng bộ chiến dịch quảng cáo → CRM    | Cao     | GD8     |
| Facebook API     | Đồng bộ lead từ Facebook → CRM        | Cao     | GD8     |
| Zalo OA API      | Đồng bộ lead từ Zalo Official Account | Trung   | GD9     |
| Email Marketing  | Kết nối Email campaign (SendGrid/Mailchimp) | Trung | GD9 |
| Slack Bot        | Gửi thông báo real-time               | Thấp    | GD10    |
| Zapier / Make    | Tích hợp low-code với các hệ thống khác | Thấp   | GD10    |
