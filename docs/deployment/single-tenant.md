# 创蓝 253 MCP Server - 单租户模式部署指南

## 适用场景

单租户模式适用于**单一客户独占部署**的场景，例如：
- 企业内部使用
- 单一客户私有化部署
- 测试/开发环境

## 特性

- 通过环境变量配置账号密码
- 工具调用时**无需**传入账号密码参数
- 配置简单，开箱即用

## 快速开始

### 1. 环境要求

- Python >= 3.10
- pip >= 21.0

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置账号密码

复制环境变量模板并编辑：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的创蓝账号信息：

```bash
# 必填：创蓝 API 账号
CHUANGLAN_ACCOUNT=M5418828

# 必填：创蓝 API 密码
CHUANGLAN_PASSWORD=58jAbUmaB5e3c5

# 可选：API 端点配置
CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
CHUANGLAN_BALANCE_URL=https://smssh1.253.com/msg/balance/json
CHUANGLAN_STATUS_URL=https://smssh1.253.com/msg/status/json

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

配置完成后，调用工具时**无需传入账号密码**：

```python
from chuanglan_mcp.tools import send_template_sms, query_balance

# 查询余额 - 无需传入账号密码
result = await query_balance()
# 返回：{"code": "0", "balance": 1000.50, "success": true}

# 发送短信 - 无需传入账号密码
result = await send_template_sms(
    phone="13800138000",
    template_id="1020299641",
    params=[{"param1": "123456"}]
)
# 返回：{"code": "000000", "msgId": "...", "successNum": 1, "success": true}
```

## 环境变量说明

| 变量 | 必填 | 默认值 | 说明 |
|------|------|--------|------|
| `CHUANGLAN_ACCOUNT` | 是 | 无 | 创蓝 API 账号 |
| `CHUANGLAN_PASSWORD` | 是 | 无 | 创蓝 API 密码 |
| `CHUANGLAN_SMS_URL` | 否 | https://smssh.253.com/msg/sms/v2/tpl/send | 短信发送地址 |
| `CHUANGLAN_BALANCE_URL` | 否 | https://smssh1.253.com/msg/balance/json | 余额查询地址 |
| `CHUANGLAN_STATUS_URL` | 否 | https://smssh1.253.com/msg/status/json | 状态报告查询地址 |
| `REQUEST_TIMEOUT` | 否 | 30 | 请求超时时间（秒） |
| `LOG_LEVEL` | 否 | INFO | 日志级别 |

## 可用工具

| 工具 | 描述 | 参数 |
|------|------|------|
| `configure_account` | 验证账号是否有效 | 无需参数（自动使用环境变量） |
| `send_template_sms` | 发送模板短信 | phone, template_id, params (无需账号密码) |
| `query_balance` | 查询余额 | 无需参数（自动使用环境变量） |
| `send_normal_sms` | 发送普通短信 | phone, content, sign (无需账号密码) |

## 部署

### 生产环境部署

```bash
# 1. 构建包
pip install build
python -m build

# 2. 安装
pip install dist/chuanglan_mcp_server-*.whl

# 3. 配置环境变量（使用系统环境变量或 .env 文件）
export CHUANGLAN_ACCOUNT=your_account
export CHUANGLAN_PASSWORD=your_password

# 4. 运行
fastmcp run chuanglan_mcp
```

## 常见问题

### Q: 如何获取创蓝账号？

A: 访问 [创蓝 253 官网](https://www.253.com/) 注册账号。

### Q: 模板 ID 如何获取？

A: 登录创蓝控制台，创建短信模板并审核通过后获得。

### Q: 如何切换账号？

A: 修改 `.env` 文件中的 `CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD`，然后重启服务器。

## 相关资源

- [创蓝 V2 API 文档](https://doc.chuanglan.com/document/HAQYSZKH9HT5Z50L)
- [创蓝 253 官网](https://www.253.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
