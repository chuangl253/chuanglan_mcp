# 架构说明

## 系统架构

创蓝 253 MCP Server 基于 FastMCP 框架构建，采用分层架构设计：

```
┌─────────────────────────────────────────┐
│           MCP Client (Claude)           │
└─────────────────┬───────────────────────┘
                  │ MCP Protocol
┌─────────────────▼───────────────────────┐
│         FastMCP Server Layer            │
│  - Tool Registration                    │
│  - Request Routing                      │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│            Tool Layer                   │
│  ├── sms.py       (短信工具)            │
│  └── balance.py   (余额工具)            │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│          Core Layer                     │
│  ├── client.py    (HTTP 客户端)         │
│  ├── config.py    (配置管理)            │
│  └── exceptions.py (异常处理)           │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│         Models Layer                    │
│  ├── request.py   (请求模型)            │
│  └── response.py  (响应模型)            │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│      Chuanglan V2 API (HTTPS)           │
└─────────────────────────────────────────┘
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
│   │   ├── client.py        # 创蓝 API 客户端
│   │   ├── config.py        # 配置管理
│   │   └── exceptions.py    # 自定义异常
│   ├── models/              # 数据模型
│   │   ├── __init__.py
│   │   ├── request.py       # 请求模型
│   │   └── response.py      # 响应模型
│   └── tools/               # 工具模块
│       ├── __init__.py
│       ├── sms.py           # 短信工具
│       └── balance.py       # 余额工具
├── tests/
├── docs/
└── [配置文件]
```

## 技术栈

- **Python 3.10+**: 核心编程语言
- **FastMCP**: MCP 服务器框架
- **Pydantic v2**: 数据验证和序列化
- **httpx**: 异步 HTTP 客户端
- **tenacity**: 重试机制
- **logging**: 标准日志库

## 凭证管理

### 优先级

1. **工具调用时传入 account 和 password** → 使用传入的值
2. **未传入** → 使用环境变量 `CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD`
3. **都未配置** → 抛出错误提示用户配置

### 数据流

```
工具调用传入 account/password
         │
         ▼
    有传入参数？
         │
    ┌────┴────┐
    ▼         ▼
   是        否
    │         │
    ▼         ▼
使用传入  检查环境变量
    │         │
    │    ┌────┴────┐
    │    ▼         ▼
    │  有配置     无配置
    │    │         │
    │    ▼         ▼
    │  使用环境变量
    │             │
    │             ▼
    │        抛出 ValueError
    ▼
创建 ChuanglanClient 实例
```

## 错误处理

项目定义了完善的异常层次结构：

```
ChuanglanError (基类)
├── ChuanglanAuthError     # 认证错误 (101, 102 等)
├── ChuanglanApiError      # API 业务错误 (104, 107, 109 等)
├── ChuanglanNetworkError  # 网络错误
└── ChuanglanTimeoutError  # 超时错误
```

## 安全特性

1. **凭证脱敏**: 日志中自动脱敏账号密码
2. **环境变量**: 支持通过环境变量管理敏感信息
3. **输入验证**: 使用 Pydantic 进行严格的参数验证

## 扩展性

### 添加新工具

1. 在 `tools/` 目录创建新模块
2. 在模块中定义工具函数（包含 `_get_credentials` 和 `create_client` 辅助函数）
3. 在 `tools/__init__.py` 中导出
4. 在 `server.py` 中注册到 MCP

### 添加新模型

1. 在 `models/` 目录创建或修改模型文件
2. 在 `models/__init__.py` 中导出
3. 在工具模块中导入使用
