# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Project: 创蓝 253 短信发送服务

企业级短信发送服务，采用标准化分层架构。

## 核心逻辑

凭证使用优先级：
1. **用户传了账户密码** → 用用户的
2. **用户没传** → 用环境变量的
3. **环境变量也没有** → 抛错提示用户

## 项目目录结构

```
D:\work\chuanglan-mcp\
├── src/
│   └── chuanglan_mcp/
│       ├── __init__.py              # 包入口，导出公共 API
│       ├── __main__.py              # 命令行入口
│       ├── server.py                # MCP 服务器入口 (FastMCP)
│       │
│       ├── core/                    # 核心模块
│       │   ├── __init__.py
│       │   ├── client.py            # 创蓝 API HTTP 客户端
│       │   ├── config.py            # 配置管理 (Pydantic Settings)
│       │   └── exceptions.py        # 自定义异常类
│       │
│       ├── models/                  # 数据模型
│       │   ├── __init__.py
│       │   ├── request.py           # 请求模型 (SmsSendRequest)
│       │   └── response.py          # 响应模型 (SmsResponse, BalanceResponse)
│       │
│       └── tools/                   # 工具函数 (MCP 工具)
│           ├── __init__.py
│           ├── sms.py               # 短信发送功能
│           └── balance.py           # 余额查询功能
│
├── tests/                           # 测试目录
│   ├── test_client.py
│   └── test_models.py
│
├── .env                             # 环境变量配置（本地开发）
├── .env.example                     # 环境变量示例
├── CLAUDE.md                        # 项目说明文档
├── pyproject.toml                   # 项目配置
└── requirements.txt                 # 依赖列表
```

## 开发命令

```bash
# 安装依赖
pip install -r requirements.txt

# 运行测试
python -m pytest tests/
```

## 环境变量

```bash
# 必填：创蓝 API 账号密码（如果使用环境变量方式）
CHUANGLAN_ACCOUNT=your_account
CHUANGLAN_PASSWORD=your_password

# API 地址配置（可选，使用默认值即可）
CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
CHUANGLAN_BALANCE_URL=https://smssh.253.com/msg/balance/v2/query
CHUANGLAN_STATUS_URL=https://smssh.253.com/msg/status/v2/query

# 其他配置（可选）
REQUEST_TIMEOUT=30
LOG_LEVEL=INFO
```

## 设计原则

1. **无状态设计**：每次调用独立获取凭证，服务端不缓存任何账号密码
2. **优先级明确**：用户传入参数 > 环境变量 > 错误提示
3. **代码复用**：`_get_credentials` 和 `create_client` 函数在 `sms.py` 和 `balance.py` 中各自定义
4. **类型安全**：使用 Pydantic 进行参数验证和类型检查

## MCP 工具

当前提供的 MCP 工具：

- `send_template_sms` - 发送模板短信
- `query_balance` - 查询账户余额

### send_template_sms 参数

根据创蓝 V2 API 规范，模板短信发送参数如下：

| 参数名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `account` | String | 是 | API 账号（不传则使用环境变量配置） |
| `password` | String | 是 | API 密码（不传则使用环境变量配置） |
| `phone` | String | 是 | 短信接收的手机号，11 位格式，多个号码用英文逗号分隔（最多 1000 个） |
| `template_id` | String | 是 | 模板 ID |
| `params` | String | 否 | 变量参数值，JSON 数组格式，如：`[{"param1":"张三","param2":"13"}]` |
| `signature` | String | 否 | 短信签名，如：`【创蓝云智】` |
| `report` | String | 否 | 状态回执开关，`"true"` 或 `"false"`，默认 `"true"` |
| `callback_url` | String | 否 | 状态回执的回调地址 |
| `uid` | String | 否 | 自定义参数，如订单号 |
| `extend` | String | 否 | 下发短信号码扩展码 |

### query_balance 参数

| 参数名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `account` | String | 是 | API 账号（不传则使用环境变量配置） |
| `password` | String | 是 | API 密码（不传则使用环境变量配置） |

## 鉴权方式

只支持**账号密码明文**鉴权方式。
