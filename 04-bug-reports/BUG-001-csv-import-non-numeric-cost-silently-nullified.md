# [资产 CSV 导入] 采购金额填入非数字文本 abc 时零报错，被静默置空（NULL）入库

## 1. 基本信息
- **缺陷编号**：BUG-001（对应测试排查编号：`CSV-01`）
- **所属模块**：资产管理 - CSV 批量导入
- **归属初步判定**：后端模型层（`SnipeModel::setPurchaseCostAttribute` + `Helper::ParseCurrency` 在校验前先将非法文本静默转为 `null`）
- **测试环境**：本地 Docker 部署 Snipe-IT `v8.8.6`（`http://localhost:8000`）+ MariaDB `11.8.10`（宿主机映射 `127.0.0.1:13306`）；浏览器：Chrome（F12 Network）
- **复现概率**：必现（1/1，构造同类非数字文本稳定复现）
- **严重程度 / 优先级**：Major / P1（不阻断导入流程，但会导致财务采购金额无声失真，且与负数校验及单条创建逻辑不一致）
- **缺陷类型**：数据完整性 / 输入校验缺陷

## 2. 影响摘要
在资产 CSV 批量导入场景下，合法数字（如 `5000`）正常落库，负数（如 `-100`）会被校验拦截；但非数字文本金额（如 `abc`）既不会在报错表中提示错误，也不会被拦截，而是被系统静默改写为 `purchase_cost = NULL` 后直接入库。相比直接报错，静默吞掉脏数据更隐蔽，容易造成业务人员误以为金额已录入成功，进而导致资产台账估值与财务对账统计失真。

## 3. 前置条件与测试数据
- **前置条件**：已登录具备资产导入权限的管理员账号，Snipe-IT 与 MariaDB 容器运行正常。
- **导入配置**：导入类型选择「资产」，**未勾选**「更新现有数值?」。
- **测试文件**：`02-test-cases/csv-samples/malformed-assets-utf8.csv`（共 7 行混合测试数据，采用逐行处理 / 部分成功策略，最终 4 行被拦截、3 行入库）。
- **本单核心对照样本**：
  - 正向对照：`ASSET-CSV-OK01`（`Purchase Cost` 为 `5000`）
  - 反向对照：`ASSET-CSV-BADCOST`（`Item Name` 为 `Bad Cost Asset`，`Purchase Cost` 为 `-100`）
  - 缺陷样本：`ASSET-CSV-TEXTCOST`（`Item Name` 为 `Text Cost Asset`，`Purchase Cost` 为 `abc`）

## 4. 复现步骤
1. 登录 Snipe-IT，进入资产 CSV 导入页面，上传 `malformed-assets-utf8.csv`。
2. 导入类型选为「资产」，保持「更新现有数值?」为**未勾选**状态，提交导入。
3. 观察页面顶部提示与 `#errors-table` 报错表（该批文件中存在其他校验失败行，页面顶部提示“警告：导入过程中出现了一些错误：”；同时伴随接口返回 `500` 与报错表横向溢出问题，分别另见 `BUG-002`、`BUG-004`）。
4. 使用 Navicat 查询 `assets` 表，并运行 Python 自动化验库脚本 `03-api-and-ai-tests/pytest-scripts/day9_db_check.py`，核对上述 3 条对照资产的落库结果。

## 5. 预期结果 vs 实际结果
- **预期结果**：
  - 与负数 `-100` 及单条创建表单校验保持一致：对非数字金额 `abc` 触发字段级校验报错，拒绝该行入库，不将其静默改写为 `NULL`。
- **实际结果（3 组对照）**：

| asset_tag | CSV 输入金额 | 报错表表现 | 数据库落库结果 | 结论 |
| :--- | :--- | :--- | :--- | :--- |
| `ASSET-CSV-OK01` | `5000` | 无报错 | 已入库：`id=11`，name 长度 `22`，`purchase_cost=5000.00`，`model_id=2`，`status_id=2`，`notes`/`deleted_at` 为 `NULL` | 符合预期 |
| `ASSET-CSV-BADCOST` | `-100` | 已拦截：`Item` 显示 `Bad Cost Asset`，字段 `purchase_cost`，提示 `The purchase cost field must be greater than or equal to 0.` | 未入库 | 符合预期 |
| **`ASSET-CSV-TEXTCOST`** | **`abc`** | **无任何报错提示（漏报）** | **已入库：`id=12`，name 长度 `15`，`purchase_cost=NULL`，`model_id=2`，`status_id=2`，`notes`/`deleted_at` 为 `NULL`** | **不符合预期（缺陷）** |

## 6. 排错证据链
- **Navicat 手工查库**：核对 `assets` 表（该批入库记录 `id=11～13`），确认 `id=12`（`ASSET-CSV-TEXTCOST`）已落库且 `purchase_cost` 为 `NULL`。
- **Python 直连自动化验库（`day9_db_check.py`）**：
  - 使用 `pymysql` + `DictCursor` + `%s` 参数化查询，账密通过环境变量注入（代码中无硬编码密码）。
  - 实跑输出（退出代码 `0`）：
    ```text
    查库结果: {'id': 12, 'asset_tag': 'ASSET-CSV-TEXTCOST', 'purchase_cost': None, 'status_id': 2}
    [PASS] 数据库直连核验通过！
    ```
  - 说明：Python 返回值中的 `None` 对应 MariaDB 存储的 `NULL`。
- **数据边界说明**：同批第 3 条入库记录 `ASSET-CSV-INJECT`（`id=13`）用于验证 CSV 公式注入防护（导出已转义为 `'=1+1`），与本缺陷无关，未混入本单统计。

## 7. 根因定界（白盒源码核验）
通过容器内读取 `app/Models/SnipeModel.php`（L70～84）与 `app/Helpers/Helper.php`（L760～773）确认完整链路：

```php
// app/Models/SnipeModel.php L70-84
public function setPurchaseCostAttribute($value)
{
    if (is_numeric($value)) {
        // value is *already* a floating-point number. Just assign it directly
        $this->attributes['purchase_cost'] = $value;

        return;
    }
    $value = Helper::ParseCurrency($value);

    if ($value == 0) {
        $value = null;
    }
    $this->attributes['purchase_cost'] = $value;
}
```

```php
// app/Helpers/Helper.php L760-773（关键收尾行）
public static function ParseCurrency($currencyString)
{
    ...
    return floatval($corrected_decimal);
}
```

- **逻辑分析**：
  - 输入 `"-100"` 时满足 `is_numeric($value)`，原样保留非法负数，随后被数值校验拦截（触发 `must be greater than or equal to 0` 报错）。
  - 输入 `"abc"` 时不满足 `is_numeric($value)`，进入 `Helper::ParseCurrency("abc")`，最终执行 `floatval("abc")` 返回 `0.0`；回到 `SnipeModel.php` L80 命中 `if ($value == 0)`，于 L81 被静默置为 `null`，从而绕过后续 `nullable|numeric` 校验直接落库。
- **修复建议（供开发参考）**：
  - 在赋值或导入前置校验阶段，区分“真正的空值（`null` / `""`）”与“非空但无法解析为数值的非法字符串”；对后者保留原值或直接抛出字段级校验错误，避免在校验前被静默转化为 `null`。

## 8. 社区查重与关联缺陷
- **GitHub Issues 查重**：
  - 存在关联历史 Issue：`#17490`（*Including $ in Purchase Cost Clears Value*）、`#9789`（金额格式解析异常）。
  - 结论：属金额解析机制引发的关联痛点，但 CSV 批量导入中纯文本被静默置空、与负数校验及单条创建不一致的行为仍具备明确复现和修复价值。
- **关联但独立的问题（单独建单，不并入本报告）**：
  - `BUG-002`（`CSV-02`）：`POST /api/v1/imports/process/1` 在存在校验失败行时硬编码返回 `500 Internal Server Error`。
  - `BUG-004`（`CSV-03`）：报错表 `#errors-table` 未对超长无空格文本换行导致第 0 列撑宽至 `2758px`，且缺 `asset_tag` / 行号定位。
