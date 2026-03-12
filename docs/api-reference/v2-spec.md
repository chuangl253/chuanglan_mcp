# 创蓝 V2 API 规范

## 接口地址

```
https://smssh.253.com/msg/sms/v2/tpl/send
```

## 认证方式

### 方式一：账号密码认证

```json
{
  "account": "your_account",
  "password": "your_password"
}
```

### 方式二：HmacSHA256 签名认证

1. 将 `md5Password`、`timestamp`、`nonce` 三个字符串排序
2. 将排序后的字符串拼接
3. 使用 `md5Password` 作为密钥，对拼接后的字符串进行 HmacSHA256 签名
4. 将签名结果添加到请求头 `X-QA-Hmac-Signature`

```json
{
  "account": "your_account",
  "timestamp": "1234567890",
  "nonce": "abc123def456"
}
```

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| account | String | 是 | API 账号 |
| password | String | 否 | API 密码（使用签名鉴权时可不传） |
| phoneNumbers | String | 是 | 手机号，逗号分隔，最多 1000 个 |
| templateId | String | 是 | 模板 ID |
| templateParamJson | String | 否 | 模板变量参数，JSON 数组格式 |
| signature | String | 否 | 短信签名 |
| report | String | 否 | 状态回执开关，true/false |
| callbackUrl | String | 否 | 状态回执回调地址 |
| uid | String | 否 | 自定义参数，最大 256 位 |
| extend | String | 否 | 扩展码 |

## 请求示例

```bash
curl -X POST https://smssh.253.com/msg/sms/v2/tpl/send \
  -H "Content-Type: application/json" \
  -d '{
    "account": "N6000001",
    "password": "your_password",
    "phoneNumbers": "13800138000",
    "templateId": "1020299641",
    "templateParamJson": "[{\"param1\": \"张三\"}]",
    "report": "true"
  }'
```

## 响应参数

| 参数 | 类型 | 说明 |
|------|------|------|
| code | String | 返回码，"000000" 表示成功 |
| msgId | String | 消息 ID（32 位纯数字） |
| time | String | 响应时间 |
| successNum | String | 提交成功数量 |
| failNum | String | 提交失败数量 |
| errorMsg | String | 错误描述 |

## 响应示例

### 成功响应

```json
{
  "code": "000000",
  "msgId": "25071018345400902898000000000001",
  "time": "2024-01-01 12:00:00",
  "successNum": 1,
  "failNum": 0
}
```

### 失败响应

```json
{
  "code": "102",
  "errorMsg": "密码错"
}
```

## 余额查询接口

### 接口地址

```
https://smssh1.253.com/msg/balance/json
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| account | String | 是 | API 账号 |
| password | String | 是 | API 密码 |

### 响应参数

| 参数 | 类型 | 说明 |
|------|------|------|
| code | String | 返回码，"0" 表示成功 |
| msg | String | 返回消息 |
| balance | String | 账户余额 |

### 响应示例

```json
{
  "code": "0",
  "msg": "查询成功",
  "balance": "1000.50"
}
```

## 状态查询接口

### 接口地址

```
https://smssh1.253.com/msg/status/json
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| account | String | 是 | API 账号 |
| password | String | 是 | API 密码 |
| taskId | String | 是 | 任务 ID |
| startTime | String | 否 | 开始时间 |
| endTime | String | 否 | 结束时间 |
| page | Integer | 否 | 页码 |
| pageSize | Integer | 否 | 每页数量 |

### 响应参数

| 参数 | 类型 | 说明 |
|------|------|------|
| code | String | 返回码 |
| msg | String | 返回消息 |
| status | Array | 状态列表 |

## 注意事项

1. **手机号格式**: 必须是 11 位数字，支持逗号分隔多个手机号
2. **模板参数**: 必须是 JSON 数组格式
3. **发送限制**: 单个手机号相同内容短信有发送频率限制
4. **时间格式**: yyyy-MM-dd HH:mm:ss
5. **编码**: 使用 UTF-8 编码

## 相关资源

- [创蓝 V2 API 官方文档](https://doc.chuanglan.com/document/HAQYSZKH9HT5Z50L)
- [创蓝 253 官网](https://www.253.com/)
