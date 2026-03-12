# 创蓝 253 MCP Server - 多租户模式部署指南

## 适用场景

多租户模式适用于**多客户共享服务**的场景，例如：
- SaaS 服务平台
- 多客户短信网关
- API 代理服务

## 特性

- 服务端**不存储**客户账号密码
- 每次工具调用都**必须传入**账号密码参数
- 支持动态切换不同客户的账号
- 更高的安全性和灵活性

## 快速开始

### 1. 环境要求

- Python >= 3.10
- pip >= 21.0

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置（无需账号密码）

复制环境变量模板（可选配置）：

```bash
cp .env.example .env
```

编辑 `.env` 文件，**不需要配置账号密码**：

```bash
# 多租户模式：不配置 CHUANGLAN_ACCOUNT 和 CHUANGLAN_PASSWORD

# 可选：API 端点配置
CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
CHUANGLAN_BALANCE_URL=https://smssh1.253.com/msg/balance/json

# 可选：请求配置
REQUEST_TIMEOUT=30
LOG_LEVEL=INFO
```

### 4. 运行服务器

```bash
# 方式一：使用 fastmcp 运行
fastmcp run src/chuanglan_mcp/server.py

# 方式二：直接运行
python -m chuanglan_mcp
```

## 使用示例

多租户模式下，每次调用工具都**必须传入账号密码**：

```python
from chuanglan_mcp.tools import send_template_sms, query_balance

# 客户 A 发送短信
result_a = await send_template_sms(
    phone="13800138000",
    template_id="1020299641",
    params=[{"param1": "123456"}],
    account="customer_a_account",  # 必填
    password="customer_a_password"  # 必填
)

# 客户 B 发送短信
result_b = await send_template_sms(
    phone="13900139000",
    template_id="1020299641",
    params=[{"param1": "789012"}],
    account="customer_b_account",  # 必填
    password="customer_b_password"  # 必填
)

# 查询特定客户的余额
balance = await query_balance(
    account="customer_a_account",  # 必填
    password="customer_a_password"  # 必填
)
```

## 环境变量说明

| 变量 | 必填 | 默认值 | 说明 |
|------|------|--------|------|
| `CHUANGLAN_ACCOUNT` | 否 | 无 | 默认账号（多租户模式不配置） |
| `CHUANGLAN_PASSWORD` | 否 | 无 | 默认密码（多租户模式不配置） |
| `CHUANGLAN_SMS_URL` | 否 | https://smssh.253.com/msg/sms/v2/tpl/send | 短信发送地址 |
| `CHUANGLAN_BALANCE_URL` | 否 | https://smssh1.253.com/msg/balance/json | 余额查询地址 |
| `REQUEST_TIMEOUT` | 否 | 30 | 请求超时时间（秒） |
| `LOG_LEVEL` | 否 | INFO | 日志级别 |

## 可用工具

| 工具 | 描述 | 必填参数 |
|------|------|----------|
| `configure_account` | 验证账号是否有效 | account, password |
| `send_template_sms` | 发送模板短信 | phone, template_id, params, **account, password** |
| `query_balance` | 查询余额 | **account, password** |
| `send_normal_sms` | 发送普通短信 | phone, content, **account, password** |

## API 接口规范

### 请求参数

所有工具调用都需要传入账号密码：

```json
{
  "name": "send_template_sms",
  "arguments": {
    "phone": "13800138000",
    "template_id": "1020299641",
    "params": [{"param1": "123456"}],
    "account": "customer_account",
    "password": "customer_password"
  }
}
```

### 返回格式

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

## 部署

### 生产环境部署

```bash
# 1. 构建包
pip install build
python -m build

# 2. 安装
pip install dist/chuanglan_mcp_server-*.whl

# 3. 配置环境变量（不配置账号密码）
export CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
export REQUEST_TIMEOUT=30

# 4. 运行
fastmcp run chuanglan_mcp
```

### Docker 部署（推荐）

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# 不设置账号密码环境变量
ENV CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send

EXPOSE 8000

CMD ["fastmcp", "run", "chuanglan_mcp"]
```

```bash
# 构建镜像
docker build -t chuanglan-mcp .

# 运行容器
docker run -p 8000:8000 chuanglan-mcp
```

## 安全建议

1. **使用 HTTPS**：确保客户端与服务器之间的通信加密
2. **日志脱敏**：账号密码在日志中会自动脱敏
3. **访问控制**：建议添加 API 网关进行访问控制和限流
4. **审计日志**：记录所有工具调用，便于追溯

## 常见问题

### Q: 忘记传入账号密码会怎样？

A: 会返回 `AUTH_REQUIRED` 错误：
```json
{"code": "AUTH_REQUIRED", "msg": "必须传入 account 和 password 参数", "success": false}
```

### Q: 如何验证客户账号是否有效？

A: 使用 `configure_account` 工具验证：
```python
result = await configure_account(
    account="customer_account",
    password="customer_password"
)
if result.get("success"):
    print("账号有效，余额:", result.get("balance"))
```

### Q: 支持同时服务多少个客户？

A: 理论上无限制，每个请求使用独立的账号密码。

## 相关资源

- [创蓝 V2 API 文档](https://doc.chuanglan.com/document/HAQYSZKH9HT5Z50L)
- [创蓝 253 官网](https://www.253.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
