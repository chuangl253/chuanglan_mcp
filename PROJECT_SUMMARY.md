# 创蓝 253 MCP Server - 项目总结

## 项目概述

这是一个企业级的创蓝 253 短信平台 MCP 服务器实现，基于 FastMCP 框架构建。

## 项目结构

```
chuanglan-mcp/
├── src/chuanglan_mcp/       # 源代码
│   ├── __init__.py          # 包初始化，导出所有公共 API
│   ├── __main__.py          # 入口点
│   ├── server.py            # MCP 服务器定义
│   ├── core/                # 核心模块
│   │   ├── client.py        # 创蓝 API 客户端
│   │   ├── config.py        # 配置管理
│   │   └── exceptions.py    # 自定义异常
│   ├── models/              # 数据模型
│   │   ├── request.py       # 请求模型
│   │   └── response.py      # 响应模型
│   └── tools/               # 工具模块
│       ├── sms.py           # 短信工具
│       └── balance.py       # 余额工具
├── tests/                   # 测试代码
├── docs/                    # 文档
├── .env.example            # 环境变量示例
├── README.md
├── pyproject.toml          # 项目配置
└── requirements.txt        # 依赖列表
```

## 核心特性

### 1. 企业级代码质量

- **完整的类型注解**: 所有函数和类都有类型注解
- **Pydantic 数据验证**: 输入参数自动验证
- **异常处理**: 分层的异常处理机制
- **日志记录**: 详细的日志输出

### 2. 可扩展性

- **模块化设计**: 清晰的模块划分
- **依赖注入**: 易于替换组件
- **配置管理**: 支持环境变量和配置文件

### 3. 可维护性

- **代码规范**: 遵循 PEP 8
- **文档完善**: 所有公共 API 都有文档字符串
- **测试覆盖**: 单元测试覆盖核心功能

### 4. 可测试性

- **单元测试**: pytest 测试套件 (43 个测试)
- **Mock 支持**: 易于模拟外部依赖
- **CI/CD**: 支持持续集成

## 安装

### 1. 环境要求

- Python >= 3.10
- pip >= 21.0

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入创蓝账号信息
```

### 4. 运行

```bash
# stdio 传输（默认，用于 Claude Desktop）
python -m chuanglan_mcp.server

# SSE 传输（用于远程服务器）
python -m chuanglan_mcp.server --transport sse --port 8000

# Streamable HTTP 传输
python -m chuanglan_mcp.server --transport streamable-http --port 8000

# HTTP POST 传输
python -m chuanglan_mcp.server --transport http --port 8000
```

## MCP 工具

| 工具 | 描述 |
|------|------|
| `send_template_sms` | 发送模板短信 |
| `query_balance` | 查询余额 |

## 凭证优先级

1. **工具调用时传入 account 和 password** → 使用传入的值
2. **未传入** → 使用环境变量 `CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD`
3. **都未配置** → 抛出错误提示用户配置

## 开发

### 运行测试

```bash
pytest tests/
```

### 代码检查

```bash
ruff check src/
ruff format src/
```

## 相关资源

- [创蓝 253 官网](https://www.253.com/)
- [创蓝 API 文档](https://doc.chuanglan.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)

## 许可证

MIT License

## 联系方式

- 技术支持：support@chuanglan.com
