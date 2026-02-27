# 创蓝 253 MCP Server - 企业版

## 项目概述

这是一个企业级的创蓝 253 短信平台 MCP 服务器实现，基于 FastMCP 框架构建。

## 项目结构

```
chuanglan-mcp/
├── src/chuanglan_mcp/       # 源代码
│   ├── __init__.py          # 包初始化，导出所有公共 API
│   ├── __main__.py          # 入口点
│   ├── server.py            # MCP 服务器定义
│   ├── client.py            # 创蓝 API 客户端
│   ├── config.py            # 配置管理 (Pydantic Settings)
│   ├── models.py            # 数据模型 (Pydantic)
│   └── exceptions.py        # 自定义异常
├── tests/                   # 测试代码
│   ├── conftest.py          # pytest 配置
│   ├── test_client.py       # 客户端测试
│   └── test_models.py       # 模型测试
├── examples/                # 使用示例
│   ├── basic_usage.py       # 基础用法
│   └── advanced_usage.py    # 高级用法
├── scripts/                 # 开发脚本
│   ├── lint.py             # 代码检查
│   └── test.py             # 运行测试
├── docs/                    # 文档
│   ├── api.md              # API 文档
│   └── deployment.md       # 部署指南
├── .env.example            # 环境变量示例
├── .gitignore
├── LICENSE
├── README.md
├── modelscope-card.yaml    # 魔搭社区卡片
├── pyproject.toml          # 项目配置
├── requirements.txt        # 生产依赖
├── requirements-dev.txt    # 开发依赖
└── setup.cfg               # 安装配置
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

- **单元测试**: pytest 测试套件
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
# 方式一：使用命令行
chuanglan-mcp

# 方式二：使用 Python 模块
python -m chuanglan_mcp
```

## MCP 工具

| 工具 | 描述 |
|------|------|
| `send_template_sms` | 发送模板短信 |
| `query_balance` | 查询余额 |
| `query_status` | 查询发送状态 |
| `send_normal_sms` | 发送普通短信 |

## 开发

### 运行测试

```bash
python scripts/test.py
```

### 代码检查

```bash
python scripts/lint.py
```

## 部署到魔搭社区

1. 访问 https://modelscope.cn/ 注册账号
2. 创建新模型
3. 上传项目文件
4. 填写模型卡片（使用 `modelscope-card.yaml`）
5. 发布版本

详细步骤请参考 `docs/deployment.md`

## 相关资源

- [创蓝 253 官网](https://www.253.com/)
- [创蓝 API 文档](https://doc.chuanglan.com/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
- [魔搭社区](https://modelscope.cn/)

## 许可证

MIT License

## 联系方式

- 技术支持：support@chuanglan.com
