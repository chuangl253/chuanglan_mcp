# 创蓝 253 MCP Server (V2 API)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code Style: Ruff](https://img.shields.io/badge/code%20style-ruff-black.svg)](https://github.com/astral-sh/ruff)

**企业级创蓝 253 短信平台 MCP 服务器** - 基于 FastMCP 框架构建，提供短信发送、余额查询、状态报告等功能的标准化 MCP 接口。

## 快速开始

### 1. 环境要求

- Python >= 3.10
- pip >= 21.0

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制 `.env.example` 为 `.env` 并填写配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件，根据您的部署模式进行配置：

**单租户模式**（推荐用于单一客户独占部署）：
```bash
CHUANGLAN_ACCOUNT=your_account
CHUANGLAN_PASSWORD=your_password
```

**多租户模式**（推荐用于 SaaS 平台）：
```bash
# 不配置账号密码，每次调用时传入
```

### 4. 运行服务

```bash
# 方式一：使用 fastmcp 运行
fastmcp run src/chuanglan_mcp/server.py

# 方式二：直接运行
python -m chuanglan_mcp
```

## 目录结构

```
chuanglan-mcp/
├── src/chuanglan_mcp/
│   ├── __init__.py          # 包初始化，导出公共接口
│   ├── __main__.py          # 入口点
│   ├── server.py            # MCP 服务器定义
│   ├── core/                # 核心组件
│   │   ├── __init__.py
│   │   ├── client.py        # 创蓝 API 客户端 (V2)
│   │   ├── config.py        # 配置管理
│   │   └── exceptions.py    # 自定义异常
│   ├── models/              # 数据模型
│   │   ├── __init__.py
│   │   ├── request.py       # 请求模型
│   │   └── response.py      # 响应模型
│   └── tools/               # 工具模块
│       ├── __init__.py
│       ├── auth.py          # 认证工具
│       ├── sms.py           # 短信工具
│       └── balance.py       # 余额工具
├── tests/
├── docs/
├── .env.example
├── README.md
├── pyproject.toml
└── requirements.txt
```

## MCP 工具

| 工具 | 描述 | 必填参数 |
|------|------|----------|
| `configure_account` | 验证账号是否有效 | 单租户：无 / 多租户：account, password |
| `send_template_sms` | 发送模板短信 | phone, template_id, params, (多租户：account, password) |
| `query_balance` | 查询余额 | 单租户：无 / 多租户：account, password |
| `send_normal_sms` | 发送普通短信 | phone, content, (多租户：account, password) |

### 工具示例

#### configure_account - 验证账号

```python
# 多租户模式
result = await configure_account(
    account="N6000001",
    password="your_password"
)
# 返回：{"success": True, "code": "0", "msg": "账号验证成功", "balance": 100.50}

# 单租户模式（需在.env 中配置账号密码）
result = await configure_account()
```

#### send_template_sms - 发送模板短信

```python
# 单条短信
result = await send_template_sms(
    phone="13800138000",
    template_id="1021143438",
    params=[{"param1": "张三", "param2": "13"}],
    account="N6000001",      # 多租户模式必填
    password="your_password"  # 多租户模式必填
)

# 多条短信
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

#### query_balance - 查询余额

```python
# 单租户模式
result = await query_balance()

# 多租户模式
result = await query_balance(
    account="N6000001",
    password="your_password"
)
```

#### send_normal_sms - 发送普通短信

```python
result = await send_normal_sms(
    phone="13800138000",
    content="您的验证码是 123456",
    sign="【公司名称】",
    account="N6000001",
    password="your_password"
)
```

## 配置说明

### 环境变量

| 变量 | 必填 | 说明 |
|------|------|------|
| `CHUANGLAN_SMS_URL` | 否 | 短信发送地址（默认：https://smssh.253.com/msg/sms/v2/tpl/send） |
| `CHUANGLAN_BALANCE_URL` | 否 | 余额查询地址（默认：https://smssh.253.com/msg/balance/json） |
| `CHUANGLAN_STATUS_URL` | 否 | 状态报告查询地址（默认：https://smssh.253.com/msg/status/json） |
| `CHUANGLAN_ACCOUNT` | 否 | 创蓝 API 账号（单租户模式必填） |
| `CHUANGLAN_PASSWORD` | 否 | 创蓝 API 密码（单租户模式必填） |
| `CHUANGLAN_API_KEY` | 否 | API 密钥（用于 HmacSHA256 签名） |
| `ENABLE_SIGNATURE` | 否 | 是否启用 HmacSHA256 签名（默认：false） |
| `REQUEST_TIMEOUT` | 否 | 请求超时时间（默认：30 秒） |
| `LOG_LEVEL` | 否 | 日志级别（默认：INFO） |

### 运行模式

#### 单租户模式

适用于单一客户独占部署的场景（企业内部使用、私有化部署）。

**特点**：
- 通过环境变量配置账号密码
- 工具调用时**无需**传入账号密码

**配置**：
```bash
# .env 文件
CHUANGLAN_ACCOUNT=M5418828
CHUANGLAN_PASSWORD=your_password
```

**使用**：
```python
# 无需传入账号密码
result = await query_balance()
result = await send_template_sms(
    phone="13800138000",
    template_id="1020299641",
    params=[{"param1": "123456"}]
)
```

📖 详细文档：[docs/single-tenant-deployment.md](docs/single-tenant-deployment.md)

#### 多租户模式

适用于多客户共享服务的场景（SaaS 平台、API 代理服务）。

**特点**：
- 服务端不存储客户账号密码
- 每次工具调用都**必须传入**账号密码

**配置**：
```bash
# .env 文件 - 不配置账号密码
CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
```

**使用**：
```python
# 必须传入账号密码
result = await send_template_sms(
    phone="13800138000",
    template_id="1020299641",
    params=[{"param1": "123456"}],
    account="customer_account",  # 必填
    password="customer_password"  # 必填
)
```

📖 详细文档：[docs/multi-tenant-deployment.md](docs/multi-tenant-deployment.md)

## 安全最佳实践

### 保护敏感凭证

⚠️ **切勿将 `.env` 文件提交到版本控制系统**

项目已配置 `.gitignore` 自动忽略 `.env` 文件。请确保：

1. 使用 `.env.example` 作为配置模板
2. 生产环境使用环境变量或密钥管理服务
3. 定期轮换 API 凭证

### 生产环境部署建议

1. **使用密钥管理服务**
   - AWS Secrets Manager
   - Azure Key Vault
   - HashiCorp Vault

2. **启用 HmacSHA256 签名鉴权**
   ```bash
   CHUANGLAN_API_KEY=your_md5_password
   ENABLE_SIGNATURE=true
   ```

3. **配置合理的超时和重试策略**
   ```bash
   REQUEST_TIMEOUT=30
   REQUEST_MAX_RETRIES=3
   REQUEST_RETRY_DELAY=1.0
   ```

## V2 API 说明

### 接口地址

```
https://smssh.253.com/msg/sms/v2/tpl/send
```

### 请求参数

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

### 响应参数

| 参数 | 类型 | 说明 |
|------|------|------|
| code | String | 返回码，"000000" 表示成功 |
| msgId | String | 消息 ID（32 位纯数字） |
| time | String | 响应时间 |
| successNum | String | 提交成功数量 |
| failNum | String | 提交失败数量 |
| errorMsg | String | 错误描述 |

### 常见返回码

| 返回码 | 说明 |
|--------|------|
| 000000 | 提交成功 |
| 101 | 无此用户 |
| 102 | 密码错 |
| 104 | 系统忙 |
| 107 | 包含错误的手机号码 |
| 109 | 无发送额度 |
| 116 | 签名不合法或未带签名 |
| 129 | JSON 格式错误 |
| 145 | 验签失败 |
| 152 | 模板不存在 |

完整返回码列表请参考 [docs/api-reference/error-codes.md](docs/api-reference/error-codes.md)

## 开发指南

### 运行测试

```bash
# 安装开发依赖
pip install -r requirements-dev.txt

# 运行所有测试
pytest tests/

# 运行测试并生成覆盖率报告
pytest tests/ --cov=chuanglan_mcp --cov-report=html
```

### 代码检查

```bash
# 运行 Ruff 检查
ruff check src/

# 运行 Ruff 格式化
ruff format src/

# 运行 mypy 类型检查
mypy src/
```

## 部署

### 本地开发

```bash
pip install -e .
```

### 生产环境

```bash
# 构建包
pip install build
python -m build

# 安装
pip install dist/chuanglan_mcp_server-*.whl
```

### Docker 部署

```bash
# 构建镜像
docker build -t chuanglan-mcp:latest .

# 运行容器
docker run -d \
  -e CHUANGLAN_ACCOUNT=your_account \
  -e CHUANGLAN_PASSWORD=your_password \
  chuanglan-mcp:latest
```

📖 详细文档：[docs/deployment/docker.md](docs/deployment/docker.md)

## 相关资源

- [创蓝 V2 API 文档](https://doc.chuanglan.com/document/HAQYSZKH9HT5Z50L)
- [创蓝 253 官网](https://www.253.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
- [MCP 协议](https://modelcontextprotocol.io/)
- [Pydantic v2 文档](https://docs.pydantic.dev/latest/)

## 许可证

MIT License

## 联系方式

- 技术支持：support@chuanglan.com
- 项目地址：https://github.com/chuanglan/chuanglan-mcp-server
