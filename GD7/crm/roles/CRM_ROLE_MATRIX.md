# Ma Trận Phân Quyền CRM (Role Matrix)

## Vai Trò (Roles)

| Role | Mã | Team | Mô tả |
|------|-----|------|-------|
| Marketing Manager | MK_MGR | Marketing | Quản lý chiến dịch, KPI, ngân sách |
| Marketing Agent | MK_AGT | Marketing | Xử lý lead, nurture, scoring |
| Sales Manager | SL_MGR | Sales | Quản lý pipeline, duyệt chiết khấu |
| Sales Agent | SL_AGT | Sales | Xử lý cơ hội, chốt deal |
| CS Manager | CS_MGR | CS | Quản lý health score, team CS |
| CS Agent | CS_AGT | CS | Onboarding, retention, support |
| System Admin | SYS_ADM | IT | Cấu hình hệ thống, users |
| Viewer | VIEWER | All | Chỉ xem báo cáo |

## Ma Trận Quyền (Permission Matrix)

### 1. Lead

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Xem (team) | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |
| Xem (all) | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| Sửa (team) | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Sửa (all) | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Chuyển stage | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Convert → MQL | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Gán lại lead | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Import CSV | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Export | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Merge lead | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |

### 2. Contact

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Xem (team) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Xem (all) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sửa (team) | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Sửa (all) | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Merge | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ |

### 3. Account

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Xem (all) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sửa (team) | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Sửa (all) | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Merge | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ |

### 4. Opportunity

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✓ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |
| Xem (team) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Xem (all) | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Sửa (team) | ✗ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |
| Sửa (all) | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Chuyển stage | ✗ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |
| Đóng Won/Lost | ✗ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ |
| Duyệt chiết khấu | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Gán Sales Agent | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ |

### 5. Campaign

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Xem (all) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sửa | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Active/Pause | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Xem ROI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

### 6. Product

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo/Sửa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Xem | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

### 7. Task & Meeting

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới (cá nhân) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Xem (cá nhân) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Xem (team) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Sửa (cá nhân) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Sửa (người khác) | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ |

### 8. Case

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo mới | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xem (team) | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
| Xem (all) | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Sửa (all) | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Đóng case | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Reopen | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xóa | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |

### 9. Onboarding & CustomerHealth

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Tạo Onboarding | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xem Onboarding | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sửa Onboarding | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Xem CustomerHealth | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| Cập nhật Health | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Update Health Score | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Thay đổi ChurnRisk | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ | ✗ |

### 10. Hệ Thống

| Hành động | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|-----------|--------|--------|--------|--------|--------|--------|---------|--------|
| Quản lý User | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Cấu hình hệ thống | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Audit Log | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ |
| Dashboards/Reports | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Export to PDF | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| API Access | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Webhook Config | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |

## Quyền Mặc Định Theo Role

| Permission | MK_MGR | MK_AGT | SL_MGR | SL_AGT | CS_MGR | CS_AGT | SYS_ADM | VIEWER |
|------------|--------|--------|--------|--------|--------|--------|---------|--------|
| Full Admin | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Create Record | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Read Record | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Edit Own | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Edit Team | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| Edit Any | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✗ |
| Delete | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Export | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Import | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |

## Ghi Chú

- **Team scope:** MK_AGT chỉ thấy/sửa Lead do Marketing tạo; SL_AGT chỉ thấy Opportunity do Sales phụ trách; CS_AGT chỉ thấy Account trong CS quản lý.
- **Manager override:** Manager được quyền xem và chỉnh sửa tất cả bản ghi trong team mình quản lý.
- **Audit trail:** Mọi hành động của MK_AGT, SL_AGT, CS_AGT đều được ghi audit log đầy đủ.
