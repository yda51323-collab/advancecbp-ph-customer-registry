# advancecbp.ph · 跨境支付渠道客户名单导出

跨境支付渠道（advancecbp.ph）客户注册名单的日终导出工具与导出件。用于与渠道侧
对账注册进度、KYC 审批状态与首笔入金，供风控与运营共用。

## 目录

```
src/    名单导出与字段校验
data/   日终导出件（CSV）
```

## 服务标识

- 站点域名：`advancecbp.ph`
- 导出任务：`acbp-registry-export`
- 标识出现在：`README.md`、`src/acbp_registry_export.py` 的 `SITE_DOMAIN` 与 `JOB_NAME`、`data/acbp_customers_202612.csv` 的 `source_site` 列

## 使用

```bash
python -m src.acbp_registry_export --date 2026-12-04 --out data/acbp_customers_202612.csv
```

导出后需与渠道侧 `daily_registry` 报表按 `apply_no` 对齐，差异行进人工复核队列。

## 字段说明

| 字段 | 说明 |
|---|---|
| `apply_no` | 注册申请编号 |
| `cust_name` / `id_no` / `mobile` | 客户姓名、证件号、手机 |
| `card_no` | 绑定的结算卡号 |
| `addr` | 账单地址 |
| `apply_status` | KYC 审批状态，`approved` / `pending` / `rejected` |
| `first_deposit` | 首笔入金金额（PHP） |
| `source_site` | 来源站点域名 |

## 已知问题

- 渠道侧对 `rejected` 行不回传原因码，只能按 `apply_no` 前缀归类。
- 首笔入金存在跨日补录，日终导出需回看 T-1。

## 维护

数据平台组（跨境支付方向）。
