# 创蓝 253 MCP Server

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![ModelScope](https://img.shields.io/badge/modelscope-ready-purple.svg)](https://modelscope.cn/)
[![Code Style: Ruff](https://img.shields.io/badge/code%20style-ruff-black.svg)](https://github.com/astral-sh/ruff)

**创蓝 253 短信平台 MCP 服务器 - 企业级实现**

基于 FastMCP 框架构建，提供短信发送、余额查询、状态报告等功能的标准化 MCP 接口。

## 特性

- 企业级代码质量
- 完整的类型注解
- Pydantic 数据验证
- 异步 I/O 支持
- 完善的错误处理
- 完整的测试覆盖
- 详细的文档
- **多租户支持**：每个客户使用自己的账号，每次调用都必须传入账号密码

## 快速开始

### 1. 环境要求

- Python >= 3.10
- pip >= 21.0

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置

```bash
# 复制环境变量模板（可选，仅用于测试）
cp .env.example .env
```

注意：多租户模式下，服务端无需配置账号密码，客户端每次调用工具时传入自己的账号密码即可。

### 4. 运行

```bash
# 方式一：使用 uvicorn 运行
fastmcp run src/chuanglan_mcp/server.py

# 方式二：直接运行
python -m chuanglan_mcp
```

## 目录结构

```
chuanglan-mcp/
├── src/
│   └── chuanglan_mcp/
│       ├── __init__.py          # 包初始化
│       ├── __main__.py          # 入口点
│       ├── server.py            # MCP 服务器定义
│       ├── client.py            # 创蓝 API 客户端
│       ├── config.py            # 配置管理
│       ├── models.py            # 数据模型
│       ├── exceptions.py        # 自定义异常
│       └── tools/               # 工具模块（按功能拆分）
│           ├── __init__.py
│           ├── auth.py          # 认证工具
│           ├── sms.py           # 短信工具
│           ├── balance.py       # 余额查询工具
│           └── status.py        # 状态查询工具
├── tests/
│   └── ...
├── docs/
│   └── ...
├── .env.example                 # 环境变量示例
├── README.md
├── pyproject.toml
└── requirements.txt
```

## MCP 工具

| 工具 | 描述 | 必填参数 |
|------|------|----------|
| `configure_account` | 验证账号是否有效 | account, password |
| `send_template_sms` | 发送模板短信 | phone, template_id, account, password |
| `query_balance` | 查询余额 | account, password |
| `query_status` | 查询发送状态 | task_id, account, password |
| `send_normal_sms` | 发送普通短信 | phone, content, account, password |

### 工具详细说明

#### configure_account

验证创蓝账号密码是否有效。

```python
result = await configure_account(
    account="your_account",
    password="your_password"
)
# 返回：{"success": True, "code": "0", "msg": "账号验证成功", "balance": 100.50}
```

#### send_template_sms

使用预设模板发送短信。

```python
result = await send_template_sms(
    phone="13800138000",
    template_id="TD20240101001",
    params={"code": "123456", "expire": "5"},
    account="your_account",
    password="your_password"
)
# 返回：{"code": "0", "msg": "发送成功", "task_id": "xxx", "success": true}
```

#### query_balance

查询账户余额。

```python
result = await query_balance(
    account="your_account",
    password="your_password"
)
# 返回：{"code": "0", "msg": "查询成功", "balance": 1000.50, "success": true}
```

#### query_status

查询短信发送状态。

```python
result = await query_status(
    task_id="xxx",
    start_time="2024-01-01 00:00:00",
    end_time="2024-01-01 23:59:59",
    account="your_account",
    password="your_password"
)
# 返回：{"code": "0", "msg": "查询成功", "statuses": [...], "success": true}
```

#### send_normal_sms

发送普通短信（不依赖模板）。

```python
result = await send_normal_sms(
    phone="13800138000",
    content="您的验证码是 123456",
    sign="【公司名称】",
    account="your_account",
    password="your_password"
)
```

## 配置说明

### 环境变量

| 变量 | 必填 | 说明 |
|------|------|------|
| `CHUANGLAN_ACCOUNT` | 否 | 创蓝 API 账号（仅测试用） |
| `CHUANGLAN_PASSWORD` | 否 | 创蓝 API 密码（仅测试用） |
| `CHUANGLAN_SMS_URL` | 否 | 短信发送地址（默认：https://smssh1.253.com/msg/json） |
| `CHUANGLAN_BALANCE_URL` | 否 | 余额查询地址（默认：https://smssh1.253.com/msg/balance/json） |
| `CHUANGLAN_STATUS_URL` | 否 | 状态报告地址（默认：https://smssh1.253.com/msg/status/json） |
| `REQUEST_TIMEOUT` | 否 | 请求超时时间（默认：30 秒） |

### 多租户模式

本服务端采用多租户模式：

1. **服务端不存储客户账号密码**：`CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD` 仅用于开发环境测试
2. **每次调用都必须传入账号密码**：客户端在调用任何工具时都需要传入 `account` 和 `password` 参数
3. **会话隔离**：每个请求使用传入的账号密码创建独立的客户端实例，确保数据隔离

```python
# 每次调用都需要传入账号密码
await send_template_sms(
    phone="13800138000",
    template_id="TD20240101001",
    params={"code": "123456"},
    account="customer_account",  # 必填
    password="customer_password"  # 必填
)
```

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

### 魔搭社区发布

1. 访问 [魔搭社区](https://modelscope.cn/) 注册账号
2. 创建新模型
3. 上传项目文件
4. 填写模型卡片
5. 发布版本

## API 返回码说明

| 返回码 | 说明 |
|--------|------|
| 0 | 发送成功 |
| 101 | 无此用户名 |
| 102 | 密码错误 |
| 103 | 账户已冻结 |
| 104 | 账户已过期 |
| 105 | 账户已停用 |
| 106 | 账户余额不足 |
| 201 | 参数错误 |
| 202 | 手机号格式错误 |
| 203 | 短信内容为空 |
| 204 | 模板 ID 不存在 |
| 205 | 模板未审核 |
| 206 | 签名格式错误 |
| 301 | 系统异常 |
| 302 | 系统繁忙 |
| 401 | 流量控制 |
| 402 | 发送频率过高 |

## 扩展开发

添加新工具非常简单，只需在 `tools/` 目录下创建新文件：

```python
# tools/new_tool.py
import logging
from typing import Optional

from ..client import ChuanglanClient
from ..exceptions import ChuanglanError
from .auth import create_client

logger = logging.getLogger(__name__)


async def new_tool(
    param1: str,
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """新工具"""
    if not account or not password:
        return {
            "code": "AUTH_REQUIRED",
            "msg": "必须传入 account 和 password 参数",
            "success": False,
        }

    try:
        client = create_client(account, password)
        # ... 实现逻辑
        return result
    except ChuanglanError as e:
        return e.to_dict() | {"success": False}
```

然后在 `tools/__init__.py` 中导出即可。

## 相关资源

- [创蓝 253 官网](https://www.253.com/)
- [创蓝 API 文档](https://doc.chuanglan.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
- [魔搭社区](https://modelscope.cn/)
- [MCP 协议](https://modelcontextprotocol.io/)

## 许可证

MIT License

## 联系方式

- 技术支持：support@chuanglan.com
- 项目地址：https://github.com/chuanglan/chuanglan-mcp-server
