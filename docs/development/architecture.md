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
│  ├── auth.py      (认证工具)            │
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
│       ├── auth.py          # 认证工具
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

## 运行模式

### 单租户模式

适用于单一客户独占部署：

1. 账号密码通过环境变量配置
2. 工具调用时无需传入凭证
3. 适合企业内部使用或私有化部署

### 多租户模式

适用于多客户共享服务：

1. 服务端不存储客户凭证
2. 每次工具调用必须传入 account/password
3. 支持动态切换不同客户账号
4. 适合 SaaS 平台或 API 代理服务

## 数据流

### 工具调用流程

```
1. MCP Client 发起工具调用
         │
         ▼
2. FastMCP 路由到对应工具函数
         │
         ▼
3. 工具函数获取凭证 (_get_credentials)
         │
         ▼
4. 创建 ChuanglanClient 实例
         │
         ▼
5. Client 发送 HTTP 请求到创蓝 API
         │
         ▼
6. 解析响应并返回结果
```

### 认证流程

```
1. 检查是否传入 account/password 参数
         │
    ┌────┴────┐
    ▼         ▼
2a. 有     2b. 无
    │         │
    ▼         ▼
使用传入   使用环境变量
    │         │
    └────┬────┘
         ▼
3. 验证凭证有效性
         │
    ┌────┴────┐
    ▼         ▼
4a. 有效   4b. 无效
    │         │
    ▼         ▼
创建 Client  抛出 ValueError
```

## 错误处理

项目定义了完善的异常层次结构：

```
ChuanglanError (基类)
├── ChuanglanAuthError     # 认证错误 (101, 102, 145 等)
├── ChuanglanApiError      # API 业务错误 (104, 107, 109 等)
├── ChuanglanValidationError # 参数验证错误
├── ChuanglanNetworkError  # 网络错误
└── ChuanglanTimeoutError  # 超时错误
```

## 安全特性

1. **凭证脱敏**: 日志中自动脱敏账号密码
2. **签名鉴权**: 支持 HmacSHA256 加密签名
3. **环境变量**: 支持通过环境变量管理敏感信息
4. **输入验证**: 使用 Pydantic 进行严格的参数验证

## 扩展性

### 添加新工具

1. 在 `tools/` 目录创建新模块
2. 在模块中定义工具函数
3. 在 `tools/__init__.py` 中导出
4. 在 `server.py` 中注册到 MCP

### 添加新模型

1. 在 `models/` 目录创建或修改模型文件
2. 在 `models/__init__.py` 中导出
3. 在工具模块中导入使用
