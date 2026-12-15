# 接口测试与 AI 辅助自动化目录说明

## 目录结构
- `postman/`：存放导出的 Postman Collection JSON 与环境变量模板（注意脱敏，勿含真实密钥）。
- `pytest-scripts/`：存放第 3 周在“先 Plan 审核 → 再生成 → 后人工核验”流程下产出的 `pytest` + `requests` 及端到端测试脚本。
- `ai-review-corrections.md`：记录人工审查 AI 生成测试脚本时发现的“假通过 / 漏断言 / 缺边界 / 未校验落库”真实纠偏案例（目标 ≥ 3 例）。
