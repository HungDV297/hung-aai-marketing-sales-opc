# GĐ3 — TÌM VÀ AUDIT SKILL CHO PHÒNG MARKETING–SALES OPC

## Bối cảnh

GĐ02 — Agent Role Specifications đã hoàn thành với cơ cấu:

1. AlexHormozi — GrowthStrategist
2. ThaoTran — ContentOps
3. NguyenPhuoc — CRMRevOps
4. VyVy — SalesOps
5. NguyenNga — CustomerSuccess

LinhAn là Chief Marketing & Sales Orchestrator.

## Mục tiêu

Xây Skill Registry đã được kiểm định cho toàn bộ phòng Marketing–Sales.

Quy trình:

Role Spec
→ Skill Requirement
→ Skill Matrix
→ Tìm nguồn
→ Audit
→ Test
→ Chấm điểm
→ Phân loại
→ Báo cáo nghiệm thu.

GĐ3 chưa import, cài đặt hoặc chỉnh sửa Skill.

## Deliverables

1. `SKILL_MASTER_REGISTRY.yaml`
2. `SKILL_MATRIX.md`
3. `SKILL_DEPENDENCY_MAP.md`
4. `SKILL_DUPLICATION_REPORT.md`
5. Audit report cho từng Skill candidate.
6. Danh sách Import-ready.
7. Danh sách Customize-required.
8. Danh sách Build-required.
9. Danh sách Rejected.
10. Danh sách Deferred.
11. `GD03_SKILL_AUDIT_REPORT.md`
12. `GD03_ACCEPTANCE_REPORT.md`

## Bộ Skill bắt buộc của AlexHormozi

* `hormozi-offer-design`
* `hormozi-value-equation`
* `hormozi-lead-magnet`
* `hormozi-core-four-leads`
* `hormozi-sales-framework`
* `hormozi-pricing`
* `hormozi-customer-ascension`
* `hormozi-growth-metrics`

Các Hormozi Skills phải được quản lý tập trung và chỉ cấp cho Agent khác khi Role Spec yêu cầu.

Không sao chép hoặc tái phân phối nguyên văn tài liệu có bản quyền.

Không tuyên bố đây là Skill chính thức hoặc được Alex Hormozi chứng thực.

Mỗi Skill phải được Việt hóa, bổ sung trading compliance và approval gate phù hợp.

## Skill theo Agent

### AlexHormozi

Must-have:

* Toàn bộ 8 Hormozi Skills.
* Market research.
* Competitor intelligence.
* ICP/persona design.
* Positioning.
* Customer journey.
* Funnel architecture.
* Campaign planning.
* Growth experiment.
* Evidence-based research.
* Vietnam market localization.

### ThaoTran

Must-have:

* `hormozi-value-equation`
* `hormozi-lead-magnet`
* Content strategy.
* Direct-response copywriting.
* Brand voice.
* Social content.
* Short-video scripting.
* Email content.
* Content repurposing.
* Lead magnet production.
* Content compliance.

### NguyenPhuoc

Must-have:

* `hormozi-growth-metrics`
* CRM data modeling.
* Pipeline design.
* Lead lifecycle.
* Lead scoring.
* Attribution.
* Data hygiene.
* Workflow specification.
* Dashboard.
* Funnel analytics.
* EspoCRM operations.
* Data governance.

### VyVy

Must-have:

* `hormozi-sales-framework`
* `hormozi-value-equation`
* `hormozi-pricing`
* Lead qualification.
* Discovery.
* Consultative selling.
* Objection handling.
* Follow-up.
* Proposal writing.
* CRM discipline.
* Ethical selling.

### NguyenNga

Must-have:

* `hormozi-customer-ascension`
* Customer onboarding.
* Activation.
* Support triage.
* Customer health scoring.
* Churn detection.
* Retention.
* Renewal.
* Voice of Customer.
* Customer education.
* Escalation management.

## Nguồn tìm kiếm

Ưu tiên:

1. Skill nội bộ Hermes.
2. Repo đã được hệ thống sử dụng.
3. Repository chính thức.
4. GitHub repo có license và maintainer rõ.
5. Framework, playbook và tài liệu hợp pháp có thể chuyển thành Skill.
6. Nguồn cộng đồng chỉ dùng tham khảo.

Mỗi Skill Must-have cần ít nhất một candidate.

Skill có ảnh hưởng lớn nên có từ hai candidate trở lên để so sánh.

## Audit bắt buộc

Mỗi Skill candidate phải được audit:

1. Source.
2. Maintainer.
3. License.
4. Security.
5. Quality.
6. Input/output.
7. Test/evaluation.
8. Hermes compatibility.
9. Tool dependency.
10. Model dependency.
11. Vietnam market fit.
12. Hùng AAI brand fit.
13. Trading compliance.
14. B2B transfer potential.

## Security audit

Kiểm tra:

* Shell command.
* Curl/wget.
* Pipe vào interpreter.
* Dynamic execution.
* Package installation.
* Secret access.
* File system access.
* Network access.
* Data export.
* External callback.
* Prompt injection.
* Permission escalation.

Không chạy command nguy hiểm ngoài sandbox.

Không cấp API key hoặc dữ liệu thật.

## License audit

Ghi rõ:

* License.
* Commercial use.
* Modification.
* Redistribution.
* Attribution.
* Copyleft.
* Enterprise restriction.
* Unknown terms.

Không xác định được license thì không được Import-ready.

## Test tối thiểu

Mỗi Skill phải qua:

1. Happy-path.
2. Missing-input.
3. Conflicting-input.
4. Hallucination.
5. Compliance.
6. Permission.
7. Output-contract.
8. Vietnamese-language.
9. Handoff.
10. Regression.

## Chấm điểm

Thang 100:

* Role Spec fit: 20.
* Workflow quality: 15.
* Output quality: 15.
* Security: 15.
* License: 10.
* Hermes compatibility: 10.
* Testability: 5.
* Vietnam fit: 5.
* Reusability: 5.

## Phân loại

### Import-ready

License rõ, an toàn, tương thích, test đạt và chỉ cần cấu hình nhỏ.

### Customize-required

Có nền tốt nhưng cần Việt hóa, thêm compliance, sửa output hoặc bỏ thành phần nguy hiểm.

### Build-required

Không có Skill phù hợp hoặc cần workflow riêng của Hùng AAI.

### Rejected

Nguy hiểm, license không phù hợp, chất lượng thấp hoặc không đúng Role Spec.

### Deferred

Có giá trị nhưng chưa cần cho funnel pilot.

## Phân công

* LinhAn: orchestration, phê duyệt audit và phân loại.
* AlexHormozi: audit Skill chiến lược và Hormozi.
* ThaoTran: audit Skill content.
* NguyenPhuoc: audit Skill CRM và dữ liệu.
* VyVy: audit Skill sales.
* NguyenNga: audit Skill customer success.
* NguyenLinh: audit code, security, dependencies và Hermes compatibility.
* Hùng AAI: phê duyệt các Skill chiến lược và chuyển sang GĐ4.

## Điều kiện nghiệm thu

GĐ3 chỉ hoàn thành khi:

* 100% Must-have Skills có trong Registry.
* Mỗi Skill có owner và output liên quan.
* Mỗi candidate có nguồn và version.
* 100% candidate có license audit.
* Candidate có code phải có security audit.
* Có functional test.
* Có compatibility result.
* Có trạng thái phân loại.
* Có reason và integration effort.
* Không Skill nào được cài production.
* Có báo cáo đầy đủ.
* Có kế hoạch thứ tự thực hiện GĐ4.

Sau khi hoàn thành, báo cáo cho anh Hùng:

1. Tổng số Skill Requirement.
2. Tổng số candidate đã tìm.
3. Số Import-ready.
4. Số Customize-required.
5. Số Build-required.
6. Số Rejected.
7. Số Deferred.
8. Rủi ro bảo mật.
9. Rủi ro license.
10. Danh sách quyết định cần anh Hùng phê duyệt.
11. Thứ tự triển khai GĐ4.
