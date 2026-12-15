# 规范缺陷单模板（Bug Report）

> 每发现一个确认有效的深度 Bug，复制本模板新建文件（如 `BUG-001-short-title.md`），并将截图/抓包/日志保存在 `evidence/` 目录下。

## 基本信息
- **缺陷编号**：BUG-XXX
- **缺陷标题**：[模块] 在 XX 条件下执行 XX 操作，导致 XX 异常结果
- **严重程度**：Blocker / Critical / Major / Minor
- **优先级**：P0 / P1 / P2 / P3
- **归属初步判定**：前端 / 后端 / 数据库 / 配置（附判定依据）
- **测试环境**：系统版本 / Docker 镜像版本 / 浏览器 / OS
- **复现概率**：必现 / 偶现（X/Y 次）

## 前置条件
1. 

## 复现步骤
1. 
2. 
3. 

## 预期结果
- 

## 实际结果
- 

## 排错证据链（必须包含至少两项）
- **浏览器 F12 Network 抓包**（请求 URL、Method、Payload、状态码、Response）：
  - 截图/记录：`evidence/BUG-XXX-network.png`
- **服务端 Linux / Docker 日志片段**：
  ```text
  [粘贴关键报错堆栈或日志行]
  ```
- **数据库（MySQL/PG）查询核对结果**：
  ```sql
  -- 粘贴核对 SQL 及结果摘要
  ```

## 根因分析与修复建议（选填，加分项）
- 
