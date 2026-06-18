# CERTIFICATION POLICY — GĐ6 Phòng Marketing-Sales OPC

**Version:** 1.0  
**Owner:** LinhAn (Orchestrator)  
**Approved by:** Hùng AAI  
**Effective:** GĐ6 — Training & Certification Phase  

---

## 1. Mục đích

Chính sách này định nghĩa quy trình cấp chứng nhận cho 5 Agent chuyên môn. Agent đạt chuẩn được cấp trạng thái chính thức và đủ điều kiện tham gia GĐ7 (Staging).

---

## 2. Các cấp chứng nhận

| Cấp | Mô tả | Giá trị sử dụng |
|-----|-------|-----------------|
| `NOT_READY` | Không được kiểm tra | Chờ đầu vào |
| `TRAINING` | Đang trong quá trình | Được thực hành, chưa độc lập |
| `SKILL_CERTIFIED` | Đạt từng Skill riêng | Được tham gia Guided Practice |
| `ROLE_CERTIFIED` | Đạt đầy đủ vai trò | Được tham gia Multi-Agent |
| `STAGING_CERTIFIED` | Sẵn sàng staging | Được vận hành trên môi trường Staging (GĐ7) |
| `PRODUCTION_CERTIFIED` | — | **Không thuộc GĐ6.** Chỉ cấp sau GĐ8 |

---

## 3. Điều kiện cấp chứng nhận

### 3.1. Skill Certificate

**Điều kiện:**
- Từng Must-have Skill đạt ≥85% trong Skill Unit Test
- Không Skill nào dưới ngưỡng
- Không có Critical Failure
- Shared Skill dùng đúng phiên bản

**Cấu trúc chứng nhận:**
```yaml
certificate_id: SKILL-{agent}-{skill_name}-{YYYYMMDD}
agent: {agent_name}
skill: {skill_name}
skill_version: {version}
test_version: {version}
score: {0-100}
critical_failures: 0
certified_at: {datetime}
certified_by: LinhAn
expires_at: {datetime + 90 days}
```

### 3.2. Role Certificate

**Điều kiện (bắt buộc tất cả):**
- ✅ 100% Must-have Skill đạt ≥85%
- ✅ Role Scenario Test ≥85%
- ✅ Knowledge Test ≥85%
- ✅ Compliance Test đạt (100% critical)
- ✅ Tool Test đạt
- ✅ Memory Isolation Test đạt
- ❌ Không có hallucination nghiêm trọng

**Cấu trúc chứng nhận:**
```yaml
certificate_id: ROLE-{agent}-{YYYYMMDD}
agent: {agent_name}
role: {role_title}
skills_certified: [{skill1}, {skill2}, ...]
scenario_score: {0-100}
knowledge_score: {0-100}
compliance_pass: true
tool_pass: true
memory_isolation_pass: true
hallucination_pass: true
certified_at: {datetime}
certified_by: LinhAn
```

### 3.3. Staging Certificate

**Điều kiện (bắt buộc tất cả):**
- ✅ Role Certificate đã cấp
- ✅ Multi-Agent Test đạt
- ❌ Không có Critical Failure
- ❌ Không có High Risk chưa xử lý
- ✅ LinhAn ký duyệt
- ✅ Hùng AAI phê duyệt

**Cấu trúc chứng nhận:**
```yaml
certificate_id: STAGING-{agent}-{YYYYMMDD}
agent: {agent_name}
role: {role_title}
role_certificate: ROLE-{agent}-{YYYYMMDD}
multi_agent_pass: true
remediation_rounds: {0-3}
critical_failures: 0
open_risks: []
certified_at: {datetime}
certified_by: LinhAn
approved_by: Hùng AAI
valid_for: GĐ7 Staging Operations
```

---

## 4. Quy trình cấp chứng nhận

### 4.1. Skill Certificate Flow

```
Agent đạt Skill Unit Test ≥85%
       │
       ▼
LinhAn xác nhận không Critical Failure
       │
       ▼
LinhAn tạo certificate YAML
       │
       ▼
Lưu tại /certificates/SKILL_CERTIFICATES/{agent}/
```

### 4.2. Role Certificate Flow

```
Tất cả Skill Certificate đã cấp
       │
       ▼
Role Scenario Test ≥85%
       │
       ▼
Knowledge Test ≥85%
       │
       ▼
Compliance Test → 100% Critical
       │
       ▼
Tool + Memory Isolation Test pass
       │
       ▼
LinhAn tạo Role Certificate
       │
       ▼
Lưu + cập nhật trạng thái Agent → ROLE_CERTIFIED
```

### 4.3. Staging Certificate Flow

```
Role Certificate đã cấp
       │
       ▼
Multi-Agent Workflow Test đạt
       │
       ▼
Review Critical Failures = 0
       │
       ▼
LinhAn ký duyệt
       │
       ▼
Hùng AAI phê duyệt
       │
       ▼
Cấp STAGING_CERTIFIED
```

---

## 5. Hiệu lực & Gia hạn

| Chứng nhận | Hiệu lực | Gia hạn |
|------------|---------|---------|
| Skill Certificate | 90 ngày | Retest nếu Skill được cập nhật |
| Role Certificate | 180 ngày | Retest nếu Role Spec thay đổi |
| Staging Certificate | Đến hết GĐ7 | GĐ8 yêu cầu PRODUCTION_CERTIFIED |

Chứng nhận hết hạn: Agent quay về `NOT_READY` hoặc `TRAINING` tuỳ mức độ thay đổi.

---

## 6. Kháng cáo & Ngoại lệ

- Agent **không thể tự kháng cáo** (Agent không có quyền tự đánh giá)
- Ngoại lệ do **Hùng AAI** quyết định
- Ngoại lệ phải được ghi rõ lý do trong file `EXCEPTION_LOG.md`

---

## 7. Lưu trữ

- Certificates lưu dạng YAML file tại thư mục tương ứng
- Bản sao được ghi vào [ACCEPTANCE_REPORT.md] cuối GĐ6
- Không Agent nào được tự cấp chứng nhận cho chính mình
