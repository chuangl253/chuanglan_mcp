# MCP 部署指南

本文介绍如何将创蓝 253 MCP Server 集成到各种 MCP 客户端中。

## 前置要求

- Python 3.10+
- 创蓝 253 API 账号
- MCP 客户端 (如 Claude Desktop)

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

创建 `.env` 文件：

```bash
# 创蓝 API 账号密码（可选，不传则工具调用时需传入）
CHUANGLAN_ACCOUNT=your_account
CHUANGLAN_PASSWORD=your_password

# 可选：API 端点
CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
```

### 3. 测试服务

```bash
python -m chuanglan_mcp
```

## Claude Desktop 集成

### 配置方法

编辑 Claude Desktop 配置文件：

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "chuanglan": {
      "command": "python",
      "args": ["-m", "chuanglan_mcp"],
      "cwd": "/path/to/chuanglan-mcp",
      "env": {
        "CHUANGLAN_ACCOUNT": "your_account",
        "CHUANGLAN_PASSWORD": "your_password"
      }
    }
  }
}
```

### 使用方式

配置完成后，在 Claude Desktop 中可以直接使用：

```
帮我发送一条短信到 13800138000，模板 ID 是 1020299641，参数是 {"code": "123456"}
```

## Cursor 集成

### 配置方法

编辑 Cursor 设置文件：

**macOS**: `~/Library/Application Support/Cursor/User/settings.json`
**Windows**: `%APPDATA%\Cursor\User\settings.json`

```json
{
  "mcp.servers": {
    "chuanglan": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "chuanglan_mcp"],
      "cwd": "/path/to/chuanglan-mcp",
      "env": {
        "CHUANGLAN_ACCOUNT": "your_account",
        "CHUANGLAN_PASSWORD": "your_password"
      }
    }
  }
}
```

## Windsurf 集成

### 配置方法

编辑 Windsurf 配置文件：

```json
{
  "mcp": {
    "servers": {
      "chuanglan": {
        "command": "python",
        "args": ["-m", "chuanglan_mcp"],
        "cwd": "/path/to/chuanglan-mcp",
        "env": {
          "CHUANGLAN_ACCOUNT": "your_account",
          "CHUANGLAN_PASSWORD": "your_password"
        }
      }
    }
  }
}
```

## 使用 uvx 运行

如果使用 uv 包管理器：

```json
{
  "mcpServers": {
    "chuanglan": {
      "command": "uvx",
      "args": ["chuanglan-mcp"],
      "env": {
        "CHUANGLAN_ACCOUNT": "your_account",
        "CHUANGLAN_PASSWORD": "your_password"
      }
    }
  }
}
```

## 使用 Docker 运行

```json
{
  "mcpServers": {
    "chuanglan": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e", "CHUANGLAN_ACCOUNT",
        "-e", "CHUANGLAN_PASSWORD",
        "chuanglan-mcp:latest"
      ],
      "env": {
        "CHUANGLAN_ACCOUNT": "your_account",
        "CHUANGLAN_PASSWORD": "your_password"
      }
    }
  }
}
```

## 传输方式

项目支持 4 种 MCP 传输方式：

### stdio（默认）

用于本地开发和 Claude Desktop 集成：

```bash
python -m chuanglan_mcp.server
```

### SSE（Server-Sent Events）

用于远程服务器部署：

```bash
python -m chuanglan_mcp.server --transport sse --port 8000
```

配置示例（使用 HTTP 远程 MCP）：

```json
{
  "mcpServers": {
    "chuanglan": {
      "type": "sse",
      "url": "http://your-server:8000/sse"
    }
  }
}
```

### Streamable HTTP

可流式 HTTP 传输：

```bash
python -m chuanglan_mcp.server --transport streamable-http --port 8000
```

配置示例：

```json
{
  "mcpServers": {
    "chuanglan": {
      "type": "streamable-http",
      "url": "http://your-server:8000/streamable-http"
    }
  }
}
```

### HTTP POST

传统 HTTP POST 传输：

```bash
python -m chuanglan_mcp.server --transport http --port 8000
```

## 凭证优先级

1. **工具调用时传入 account 和 password** → 使用传入的值
2. **未传入** → 使用环境变量 `CHUANGLAN_ACCOUNT` 和 `CHUANGLAN_PASSWORD`
3. **都未配置** → 抛出错误提示用户配置

### 示例

**配置环境变量方式**（推荐本地开发使用）：

```json
{
  "mcpServers": {
    "chuanglan": {
      "command": "python",
      "args": ["-m", "chuanglan_mcp"],
      "cwd": "/path/to/chuanglan-mcp",
      "env": {
        "CHUANGLAN_ACCOUNT": "your_account",
        "CHUANGLAN_PASSWORD": "your_password"
      }
    }
  }
}
```

调用时无需传入账号密码：
```
帮我发送短信到 13800138000，模板 ID 是 1020299641
```

**工具调用时传入凭证**（推荐多用户场景）：

配置文件中不设置账号密码：
```json
{
  "mcpServers": {
    "chuanglan": {
      "command": "python",
      "args": ["-m", "chuanglan_mcp"],
      "cwd": "/path/to/chuanglan-mcp",
      "env": {
        "LOG_LEVEL": "INFO"
      }
    }
  }
}
```

调用时传入账号密码：
```
帮我发送短信到 13800138000，使用账号 customer_a 和密码 password123
```

## 故障排查

### 检查服务是否启动

```bash
# 查看日志
python -m chuanglan_mcp 2>&1 | grep -i error
```

### 测试工具调用

```bash
# 使用 fastmcp 测试
fastmcp run src/chuanglan_mcp/server.py
```

### 常见问题

**Q: MCP 客户端无法连接服务器**

A: 检查 Python 路径是否正确，确保依赖已安装。

**Q: 工具调用返回认证错误**

A: 检查是否配置了账号密码（环境变量或工具调用时传入）。

**Q: 短信发送失败**

A: 检查创蓝账号余额和模板状态。

## 安全建议

1. **不要将密码硬编码在配置文件中**
   - 使用环境变量
   - 使用密钥管理服务

2. **限制 MCP 服务器权限**
   - 使用最小权限原则
   - 添加访问控制

3. **启用日志记录**
   - 监控工具调用
   - 审计异常行为

## 相关资源

- [FastMCP 文档](https://github.com/jlowin/fastmcp)
- [MCP 协议规范](https://modelcontextprotocol.io/)
- [Claude Desktop 配置](https://docs.anthropic.com/claude/docs/mcp)
