# Quan Hệ Giữa Các Entity trong CRM

## Sơ Đồ Quan Hệ Tổng Quan

```
Campaign ──< Lead ──< Opportunity ──< Onboarding ──< CustomerHealth
              │            │
              │            └──> Case
              │
              ├──> Contact ──< Account
              │       │            │
              │       │            ├──> Case
              │       │            ├──> Opportunity
              │       │            ├──> Onboarding
              │       │            └──> CustomerHealth
              │       │
              │       └──> ReportsTo (self-referencing)
              │
              ├──> Task (polymorphic parent)
              └──> Meeting (polymorphic parent)

Product ──< Opportunity (qua LineItem / Quote)
```

## Chi Tiết Từng Quan Hệ

### 1. Campaign → Lead
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Campaign : N Lead | Một chiến dịch tạo ra nhiều Lead |
| Field FK | `Lead.campaignId` → `Campaign.campaignId` (string) | |
| Optional | Có thể Lead không thuộc Campaign nào | |

### 2. Lead → Contact
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Lead : 0..1 Contact | Khi Lead được convert thành Contact |
| Field FK | `Lead.convertedToContactId` → `Contact.id` | |
| Optional | Chỉ có khi Lead được chuyển thành MQL+ | |

### 3. Lead → Account
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Lead : 0..1 Account | Khi Lead được convert kèm Account |
| Field FK | `Lead.convertedToAccountId` → `Account.id` | |
| Optional | Có thể không có Account khi convert | |

### 4. Lead → Opportunity
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Lead : 0..1 Opportunity | Khi Lead được convert thành cơ hội |
| Field FK | `Lead.convertedToOpportunityId` → `Opportunity.id` | |
| Optional | Lead có thể không tạo Opportunity | |

### 5. Lead → Task
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Lead : N Task | |
| Field FK | `Task.parentType="Lead"` + `Task.parentId` → `Lead.id` | Polymorphic |
| Optional | | |

### 6. Lead → Meeting
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Lead : N Meeting | |
| Field FK | `Meeting.parentType="Lead"` + `Meeting.parentId` → `Lead.id` | Polymorphic |
| Optional | | |

### 7. Account → Contact
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Account : N Contact | Một công ty có nhiều liên hệ |
| Field FK | `Contact.accountId` → `Account.id` | |
| Bắt buộc | Contact luôn thuộc một Account | |

### 8. Account → Opportunity
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Account : N Opportunity | |
| Field FK | `Opportunity.accountId` → `Account.id` | |
| Bắt buộc | Cơ hội luôn gắn với một Account | |

### 9. Account → Case
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Account : N Case | |
| Field FK | `Case.accountId` → `Account.id` | |
| Bắt buộc | Case luôn gắn với một Account | |

### 10. Account → Onboarding
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Account : 0..1 Onboarding | |
| Field FK | `Onboarding.accountId` → `Account.id` | |
| Optional | Chỉ Customer mới có Onboarding | |

### 11. Account → CustomerHealth
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Account : 0..1 CustomerHealth | |
| Field FK | `CustomerHealth.accountId` → `Account.id` | |
| Unique | Mỗi Account chỉ có một bản ghi health | |

### 12. Contact → Opportunity
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| Một Contact có thể là liên hệ chính của nhiều Opportunity | |
| Field FK | `Opportunity.contactId` → `Contact.id` | |
| Optional | | |

### 13. Contact → Case
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Contact : N Case | |
| Field FK | `Case.contactId` → `Contact.id` | |
| Optional | | |

### 14. Contact → Contact (self-referencing)
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| Many-to-One (self) | N Contact : 1 Contact | Quan hệ báo cáo |
| Field FK | `Contact.reportsTo` → `Contact.id` | |
| Optional | | |

### 15. Opportunity → Onboarding
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-One | 1 Opportunity : 0..1 Onboarding | Sau khi ClosedWon |
| Field FK | `Onboarding.opportunityId` → `Opportunity.id` | |
| Optional | | |

### 16. Opportunity → Case
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| One-to-Many | 1 Opportunity : N Case | |
| Field FK | `Case.opportunityId` → `Opportunity.id` | |
| Optional | | |

### 17. Opportunity → Product (qua bảng trung gian)
| Loại | Cardinality | Mô tả |
|------|-------------|-------|
| Many-to-Many | N Opportunity : M Product | Qua bảng OpportunityLineItem/QuoteItem |
| Bảng trung gian | `OpportunityLineItem(opportunityId, productId, quantity, unitPrice, totalPrice)` | |
| Optional | | |

### 18. Polymorphic: Task ↔ Parent Entity
| ParentType | Target Entity | FK Field |
|------------|---------------|----------|
| Lead | Lead | `Task.parentId` → `Lead.id` |
| Contact | Contact | `Task.parentId` → `Contact.id` |
| Account | Account | `Task.parentId` → `Account.id` |
| Opportunity | Opportunity | `Task.parentId` → `Opportunity.id` |
| Case | Case | `Task.parentId` → `Case.id` |

### 19. Polymorphic: Meeting ↔ Parent Entity
| ParentType | Target Entity | FK Field |
|------------|---------------|----------|
| Lead | Lead | `Meeting.parentId` → `Lead.id` |
| Contact | Contact | `Meeting.parentId` → `Contact.id` |
| Account | Account | `Meeting.parentId` → `Account.id` |
| Opportunity | Opportunity | `Meeting.parentId` → `Opportunity.id` |
| Case | Case | `Meeting.parentId` → `Case.id` |

## Tổng Kết Cardinality

| Entity A | Entity B | Cardinality | Bắt buộc |
|----------|----------|-------------|----------|
| Campaign | Lead | 1:N | Không |
| Lead | Contact | 1:0..1 | Không |
| Lead | Account | 1:0..1 | Không |
| Lead | Opportunity | 1:0..1 | Không |
| Lead | Task | 1:N | Không |
| Contact | Account | N:1 | Có |
| Contact | Contact (self) | N:1 | Không |
| Account | Opportunity | 1:N | Có |
| Account | Case | 1:N | Có |
| Account | Onboarding | 1:0..1 | Không |
| Account | CustomerHealth | 1:0..1 | Không |
| Opportunity | Onboarding | 1:0..1 | Không |
| Opportunity | Product | M:N | Không |
| Opportunity | Task | 1:N | Không |
| Opportunity | Meeting | 1:N | Không |
| Contact | Opportunity | 1:N | Không |
| Contact | Case | 1:N | Không |
| Product | Opportunity | N:M | Không |
| Case | Task | 1:N | Không |
| Case | Meeting | 1:N | Không |
