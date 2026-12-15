# 测试计划（Test Plan）

> **编写阶段**：第 1 周（部署跑通被测系统后由本人梳理填写）

## 1. 被测系统信息
- **项目名称**：Snipe-IT（开源 IT 资产管理系统）
- **仓库地址**：https://github.com/grokability/snipe-it
- **部署版本 / Commit / Docker 镜像 Tag**：v8.8.6（Docker 镜像 `snipe/snipe-it:latest`）
- **部署环境**：Windows 11 家庭中文版 / Docker Desktop（WSL2） / MariaDB 11.8.10（镜像 `mariadb:11`） / Chrome

## 2. 测试范围（In Scope / Out of Scope）
### 2.1 本次纳入测试（In Scope）
- 

### 2.2 本次暂不纳入（Out of Scope）
- 

## 3. 测试策略与测试方法
- **功能测试**：等价类划分、边界值分析、判定表、场景法
- **接口测试**：鉴权、入参校验、状态码与响应体、数据库落库一致性
- **异常与安全基础**：越权访问（水平/垂直越权）、重复提交/并发、弱网/断网
- **AI 辅助自动化**：核心链路 `pytest` + `requests` 与端到端脚本（严格执行“Plan 审核 → 运行 → 人工核验断言与落库”）

## 4. 准入与准出标准
- **准入标准（冒烟通过）**：
- **准出标准**：

## 5. 风险点与应对策略
- 
