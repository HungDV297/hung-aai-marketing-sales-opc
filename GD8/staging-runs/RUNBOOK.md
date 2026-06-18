# GD8 STAGING RUNBOOK

Run date: 2026-06-18T14:49:25Z
Campaign: CAMP-2026-001

Steps:
1. Verify EspoCRM API via local staging URL.
2. Run MCP smoke permissions with espocrm-mcp-minimal `.venv`.
3. Create fake staging lead.
4. Update lead status and note.
5. Create next-action task.
6. Touch opportunity stage through staging MCP function.
7. Touch account onboarding and health through staging MCP function.
8. Run permission denial and delete attempt.
9. Run 100-read load test.
10. Generate GD8 reports.
