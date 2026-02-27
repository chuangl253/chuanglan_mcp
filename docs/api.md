# API 文档

## 概述

创蓝 253 MCP Server 提供以下 MCP 工具：

| 工具 | 描述 | 认证 |
|------|------|------|
| `send_template_sms` | 发送模板短信 | 需要 |
| `query_balance` | 查询余额 | 需要 |
| `query_status` | 查询发送状态 | 需要 |
| `send_normal_sms` | 发送普通短信 | 需要 |

## 配置

### 环境变量

| 变量 | 必填 | 默认值 | 说明 |
|------|------|--------|------|
| `CHUANGLAN_ACCOUNT` | 是 | - | 创蓝 API 账号 |
| `CHUANGLAN_PASSWORD` | 是 | - | 创蓝 API 密码 |
| `CHUANGLAN_SMS_URL` | 否 | `https://smssh1.253.com/msg/json` | 短信发送地址 |
| `CHUANGLAN_BALANCE_URL` | 否 | `https://smssh1.253.com/msg/balance/json` | 余额查询地址 |
| `CHUANGLAN_STATUS_URL` | 否 | `https://smssh1.253.com/msg/status/json` | 状态报告地址 |
| `REQUEST_TIMEOUT` | 否 | `30` | 请求超时时间（秒） |
| `REQUEST_MAX_RETRIES` | 否 | `3` | 最大重试次数 |
| `REQUEST_RETRY_DELAY` | 否 | `1.0` | 重试延迟（秒） |
| `LOG_LEVEL` | 否 | `INFO` | 日志级别 |

## 工具详情

### send_template_sms

发送模板短信。

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `phone` | string | 是 | 接收手机号，支持单个手机号或逗号分隔的多个手机号 |
| `template_id` | string | 是 | 模板 ID，需在创蓝平台提前创建并审核通过 |
| `params` | object | 否 | 模板变量参数，如：`{"code": "123456"}` |
| `extend` | string | 否 | 扩展码 |
| `batch_id` | string | 否 | 批次 ID |

**返回：**

```json
{
  "code": "0",
  "msg": "发送成功",
  "task_id": "xxx",
  "success": true
}
```

**示例：**

```python
result = await send_template_sms(
    phone="13800138000",
    template_id="TD20240101001",
    params={"code": "123456", "expire": "5"}
)
```

### query_balance

查询账户余额。

**参数：** 无

**返回：**

```json
{
  "code": "0",
  "msg": "查询成功",
  "balance": 1000.50,
  "success": true
}
```

**示例：**

```python
result = await query_balance()
print(f"账户余额：{result['balance']}")
```

### query_status

查询短信发送状态。

**参数：**

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `task_id` | string | 是 | - | 任务 ID，发送短信时返回 |
| `start_time` | string | 否 | - | 开始时间，格式：`yyyy-MM-dd HH:mm:ss` |
| `end_time` | string | 否 | - | 结束时间，格式：`yyyy-MM-dd HH:mm:ss` |
| `page` | int | 否 | 1 | 页码 |
| `page_size` | int | 否 | 50 | 每页数量 |

**返回：**

```json
{
  "code": "0",
  "msg": "查询成功",
  "statuses": [
    {
      "phone": "13800138000",
      "status": "DELIVRD",
      "send_time": "2024-01-01 10:00:00",
      "receive_time": "2024-01-01 10:00:01"
    }
  ],
  "total": 1,
  "page": 1,
  "page_size": 50,
  "success": true
}
```

**示例：**

```python
result = await query_status(
    task_id="xxx",
    start_time="2024-01-01 00:00:00",
    end_time="2024-01-01 23:59:59"
)
```

### send_normal_sms

发送普通短信（兼容模式）。

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `phone` | string | 是 | 接收手机号 |
| `content` | string | 是 | 短信内容 |
| `sign` | string | 否 | 短信签名 |

**返回：** 同 `send_template_sms`

**示例：**

```python
result = await send_normal_sms(
    phone="13800138000",
    content="您的验证码是 123456",
    sign="【公司名称】"
)
```

## 错误码

### 认证错误 (101-106)

| 错误码 | 说明 |
|--------|------|
| 101 | 无此用户名 |
| 102 | 密码错误 |
| 103 | 账户已冻结 |
| 104 | 账户已过期 |
| 105 | 账户已停用 |
| 106 | 账户余额不足 |

### 业务错误 (201-206)

| 错误码 | 说明 |
|--------|------|
| 201 | 参数错误 |
| 202 | 手机号格式错误 |
| 203 | 短信内容为空 |
| 204 | 模板 ID 不存在 |
| 205 | 模板未审核 |
| 206 | 签名格式错误 |

### 系统错误 (301-302)

| 错误码 | 说明 |
|--------|------|
| 301 | 系统异常 |
| 302 | 系统繁忙 |

### 流控错误 (401-402)

| 错误码 | 说明 |
|--------|------|
| 401 | 流量控制 |
| 402 | 发送频率过高 |

## Python SDK 使用示例

### 初始化客户端

```python
from chuanglan_mcp import ChuanglanClient, settings

client = ChuanglanClient(settings)
```

### 发送短信

```python
result = await client.send_template_sms(
    phone="13800138000",
    template_id="TD20240101001",
    params={"code": "123456"}
)
```

### 错误处理

```python
from chuanglan_mcp import ChuanglanAuthError, ChuanglanApiError

try:
    result = await client.send_template_sms(
        phone="13800138000",
        template_id="TD20240101001",
        params={"code": "123456"}
    )
except ChuanglanAuthError as e:
    print(f"认证失败：{e}")
except ChuanglanApiError as e:
    print(f"API 错误：{e}")
except Exception as e:
    print(f"未知错误：{e}")
```

### 关闭客户端

```python
await client.close()
```

## 相关资源

- [创蓝 253 官方文档](https://doc.chuanglan.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
