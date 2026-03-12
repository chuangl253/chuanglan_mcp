# MCP 工具说明

本文档详细说明所有可用的 MCP 工具。

## 工具列表

| 工具 | 描述 |
|------|------|
| [`send_template_sms`](#send_template_sms) | 发送模板短信 |
| [`query_balance`](#query_balance) | 查询账户余额 |

---

## send_template_sms

使用预设模板发送短信（V2 接口）。

### 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `phone` | string | 是 | 接收手机号，支持逗号分隔多个 |
| `template_id` | string | 是 | 模板 ID |
| `params` | array | 否 | 模板变量参数 |
| `signature` | string | 否 | 短信签名 |
| `report` | string | 否 | 状态回执开关，默认"true" |
| `callback_url` | string | 否 | 状态回执回调地址 |
| `uid` | string | 否 | 自定义参数 |
| `extend` | string | 否 | 扩展码 |
| `account` | string | 否 | 创蓝 API 账号（不传则使用环境变量配置） |
| `password` | string | 否 | 创蓝 API 密码（不传则使用环境变量配置） |

### params 参数格式

```json
[
  {"param1": "张三", "param2": "13"},
  {"param1": "李四", "param2": "88"}
]
```

### 返回值

```json
{
  "code": "000000",
  "msg": "",
  "msgId": "25071018345400902898000000000001",
  "time": "2024-01-01 12:00:00",
  "successNum": 1,
  "failNum": 0,
  "success": true
}
```

### 示例

**传入账号密码**:
```python
result = await send_template_sms(
    phone="13800138000",
    template_id="1021143438",
    params=[{"param1": "张三", "param2": "13"}],
    account="N6000001",
    password="your_password"
)
```

**使用环境变量配置的账号**:
```python
# 前提：在环境变量中配置 CHUANGLAN_ACCOUNT 和 CHUANGLAN_PASSWORD
result = await send_template_sms(
    phone="13800138000",
    template_id="1021143438",
    params=[{"param1": "张三", "param2": "13"}]
)
```

---

## query_balance

查询账户余额。

### 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `account` | string | 否 | 创蓝 API 账号（不传则使用环境变量配置） |
| `password` | string | 否 | 创蓝 API 密码（不传则使用环境变量配置） |

### 返回值

```json
{
  "code": "0",
  "msg": "查询成功",
  "balance": 1000.50,
  "success": true
}
```

### 示例

**传入账号密码**:
```python
result = await query_balance(
    account="N6000001",
    password="your_password"
)
```

**使用环境变量配置的账号**:
```python
# 前提：在环境变量中配置 CHUANGLAN_ACCOUNT 和 CHUANGLAN_PASSWORD
result = await query_balance()
```

---

## 凭证优先级

1. **工具调用时传入 account 和 password** → 使用传入的值
2. **未传入** → 使用环境变量 `CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD`
3. **都未配置** → 抛出错误提示用户配置

---

## 错误处理

所有工具返回统一的错误格式：

```json
{
  "code": "ERROR_CODE",
  "msg": "错误描述",
  "success": false
}
```

### 常见错误码

| 错误码 | 说明 |
|--------|------|
| `VALUE_ERROR` | 参数错误（如未提供账号密码） |
| `000000` | 提交成功 |
| `101` | 无此用户 |
| `102` | 密码错 |
| `104` | 系统忙 |
| `107` | 包含错误的手机号码 |
| `109` | 无发送额度 |
| `116` | 签名不合法或未带签名 |
| `129` | JSON 格式错误 |
| `152` | 模板不存在 |

完整错误码列表参考 [错误码文档](error-codes.md)。
