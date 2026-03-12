# MCP 工具说明

本文档详细说明所有可用的 MCP 工具。

## 工具列表

| 工具 | 描述 | 模式 |
|------|------|------|
| [`configure_account`](#configure_account) | 验证账号是否有效 | 多租户/单租户 |
| [`send_template_sms`](#send_template_sms) | 发送模板短信 | 多租户/单租户 |
| [`query_balance`](#query_balance) | 查询账户余额 | 多租户/单租户 |
| [`send_normal_sms`](#send_normal_sms) | 发送普通短信 | 多租户/单租户 |

---

## configure_account

验证创蓝账号密码是否有效（通过查询余额验证）。

### 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `account` | string | 多租户必填 | 创蓝 API 账号 |
| `password` | string | 多租户必填 | 创蓝 API 密码 |

### 返回值

```json
{
  "success": true,
  "code": "0",
  "msg": "账号验证成功",
  "account": "M541****",
  "balance": 100.50
}
```

### 示例

**多租户模式**:
```python
result = await configure_account(
    account="N6000001",
    password="your_password"
)
```

**单租户模式**:
```python
result = await configure_account()
```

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
| `account` | string | 多租户必填 | 创蓝 API 账号 |
| `password` | string | 多租户必填 | 创蓝 API 密码 |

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

**单条短信**:
```python
result = await send_template_sms(
    phone="13800138000",
    template_id="1021143438",
    params=[{"param1": "张三", "param2": "13"}],
    account="N6000001",
    password="your_password"
)
```

**多条短信**:
```python
result = await send_template_sms(
    phone="13800138000,13900139000",
    template_id="1021143438",
    params=[
        {"param1": "张三", "param2": "13"},
        {"param1": "李四", "param2": "88"}
    ],
    account="N6000001",
    password="your_password"
)
```

---

## query_balance

查询账户余额。

### 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `account` | string | 多租户必填 | 创蓝 API 账号 |
| `password` | string | 多租户必填 | 创蓝 API 密码 |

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

**多租户模式**:
```python
result = await query_balance(
    account="N6000001",
    password="your_password"
)
```

**单租户模式**:
```python
result = await query_balance()
```

---

## send_normal_sms

发送普通短信（不依赖模板）。

### 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `phone` | string | 是 | 接收手机号 |
| `content` | string | 是 | 短信内容 |
| `sign` | string | 否 | 短信签名 |
| `account` | string | 多租户必填 | 创蓝 API 账号 |
| `password` | string | 多租户必填 | 创蓝 API 密码 |

### 返回值

```json
{
  "code": "000000",
  "msg": "",
  "msgId": "25071018345400902898000000000001",
  "successNum": 1,
  "failNum": 0,
  "success": true
}
```

### 示例

```python
result = await send_normal_sms(
    phone="13800138000",
    content="您的验证码是 123456",
    sign="【公司名称】",
    account="N6000001",
    password="your_password"
)
```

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
| `AUTH_REQUIRED` | 未提供账号密码 |
| `VALIDATION_ERROR` | 参数验证失败 |
| `000000` | 提交成功 |
| `101` | 无此用户 |
| `102` | 密码错 |
| `104` | 系统忙 |
| `107` | 包含错误的手机号码 |
| `109` | 无发送额度 |
| `116` | 签名不合法或未带签名 |
| `129` | JSON 格式错误 |
| `145` | 验签失败 |
| `152` | 模板不存在 |

完整错误码列表参考 [错误码文档](error-codes.md)。
