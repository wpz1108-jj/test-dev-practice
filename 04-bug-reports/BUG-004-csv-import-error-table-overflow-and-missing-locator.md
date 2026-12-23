# [资产 CSV 导入报错页] 超长无空格文本撑破报错表（2758px 溢出），且缺行号/资产编号定位

## 1. 基本信息
- **缺陷编号**：BUG-004（对应测试排查编号：`CSV-03`）
- **所属模块**：资产管理 - CSV 导入结果页（`#errors-table` 报错表）
- **归属初步判定**：前端样式 + 后端错误定位信息缺失（CSS 未对报错表单元格做长词强制折行；错误明细仅展示 `Item Name` 未附带 CSV 行号或 `asset_tag`）
- **测试环境**：本地 Docker 部署 Snipe-IT `v8.8.6`（`http://localhost:8000`）；浏览器：Chrome（F12 Elements / Computed）
- **复现概率**：必现（CSV 含超长无空格名称或空 `Item Name` 校验失败行即复现）
- **严重程度 / 优先级**：Minor / P3（不影响后端拦截逻辑，但批量导入几百条资产出错时，页面撑爆且没法快速对应回原 CSV 哪一行，排查成本高）
- **缺陷类型**：前端 UI 溢出 / 可用性缺陷

## 2. 影响摘要
批量导入 CSV 失败后，业务人员需要看 `#errors-table` 去改错重传。但实测中遇到两类很影响排查效率的问题：
1. 只要某条失败记录的名称是超长无空格字符串（如 300 个连续 `A`），表格第 0 列会被硬撑到 `2758px`，直接把右侧的报错字段和报错原因挤出屏幕外；
2. 如果失败的那一行刚好没填 `Item Name`（比如 `ASSET-CSV-EMPTY`），报错表里第一列 `Item` 直接是空的，表格又不显示 CSV 行号或 `asset_tag`，遇到大文件报错时根本不知道是原表哪一行出了问题。

## 3. 前置条件与测试数据
- **测试文件**：`02-test-cases/csv-samples/malformed-assets-utf8.csv`，重点行：
  - 第 4 行：`ASSET-CSV-EMPTY,,Laptops,,Ready to Deploy,2000,Missing item name and model`（`Item Name` 和 `Model Name` 均为空）
  - 第 7 行：`ASSET-CSV-LONG,AAA...(共 300 个连续 A),Laptops,ThinkPad X1,Ready to Deploy,1000,...`（超 255 字符）

## 4. 复现步骤
1. 登录 Snipe-IT，进入资产 CSV 导入页面，上传 `malformed-assets-utf8.csv`。
2. 导入类型选「资产」，不勾选「更新现有数值?」，点击提交。
3. 待页面展示 `#errors-table` 报错表后，观察页面布局，并用 Chrome F12 检查 `#errors-table` 第 0 列宽度以及 `ASSET-CSV-EMPTY` 对应报错行的内容。

## 5. 预期结果 vs 实际结果
- **预期结果**：
  - 报错表单元格对超长无空格文本自动换行或做合理宽度限制（如 `overflow-wrap: anywhere` / `word-break: break-all`），右侧报错列保持在可视区或容器内优雅滚动，不撑破整页布局；
  - 每条报错至少标明 CSV 原始行号或唯一标识 `asset_tag`，哪怕 `Item Name` 为空也能一眼定位原文件对应行。
- **实际结果**：
  - `ASSET-CSV-LONG` 虽然被后端正确拦截未入库，但 300 个连续 `A` 未折行，通过 F12 实测把 `#errors-table` 第 0 列撑宽至 **`2758px`**，导致表格严重横向溢出屏幕，右侧报错原因被顶出视野；
  - `ASSET-CSV-EMPTY` 触发缺 `model_id` 报错时，表格 `Item` 列展示为空白，既没有显示 `ASSET-CSV-EMPTY`，也没有显示所在 CSV 行号。

## 6. 排错证据链
- **F12 Elements / 布局核验**：选中 `#errors-table` 第 0 列，实测渲染宽度为 **`2758px`**，确认缺少针对无空格长字符串的强制折行样式。
- **数据对照**：确认 `ASSET-CSV-LONG` 与 `ASSET-CSV-EMPTY` 均未写入 `assets` 表，后端校验本身生效，问题定位在报错展示层和错误回显字段设计。

## 7. 修复建议
- **前端样式**：给 `#errors-table td` 增加 `word-break: break-all; overflow-wrap: anywhere;` 并限制列最大宽度（或对超长文本做截断 + tooltip 悬浮查看原文）。
- **后端回显**：导入报错结构中补充 `row_number`（CSV 行号）和 `asset_tag` 字段，并在前端报错表优先展示，避免 `Item Name` 为空时无法定位源数据。
