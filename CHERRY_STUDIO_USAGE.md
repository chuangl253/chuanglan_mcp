# Cherry Studio 使用指南

## 什么是 Cherry Studio

Cherry Studio 是一款支持 MCP（Model Context Protocol）的桌面客户端，可以连接各种 AI 模型并调用 MCP 服务器提供的工具。

## 配置创蓝 MCP Server

### 方式一：本地开发环境

1. **安装依赖**
```bash
cd D:\work\chuanglan-mcp
pip install -r requirements.txt
```

2. **配置环境变量（可选）**
复制 `.env.example` 为 `.env`：
```bash
# 创蓝 API 账号密码（可选，不配置则工具调用时需传入）
CHUANGLAN_ACCOUNT=N6000001
CHUANGLAN_PASSWORD=your_password
```

3. **在 Cherry Studio 中配置**

打开 Cherry Studio，进入设置 → MCP Servers，添加：

```json
{
  "name": "chuanglan-mcp",
  "type": "stdio",
  "command": "D:\\program\\anaconda\\python.exe",
  "args": ["-m", "chuanglan_mcp.server"],
  "cwd": "D:\\work\\chuanglan-mcp",
  "env": {
    "CHUANGLAN_ACCOUNT": "N6000001",
    "CHUANGLAN_PASSWORD": "your_password"
  }
}
```

### 方式二：使用 npx

```json
{
  "name": "chuanglan-mcp",
  "type": "stdio",
  "command": "npx",
  "args": ["-y", "fastmcp@latest", "run", "D:\\work\\chuanglan-mcp\\src\\chuanglan_mcp\\server.py"]
}
```

### 方式三：使用 uvx

```json
{
  "name": "chuanglan-mcp",
  "type": "stdio",
  "command": "uvx",
  "args": ["fastmcp", "run", "D:\\work\\chuanglan-mcp\\src\\chuanglan_mcp\\server.py"]
}
```

### 方式四：SSE 远程服务器

```json
{
  "name": "chuanglan-mcp",
  "type": "sse",
  "url": "http://your-server:8000/sse"
}
```

## 可用工具

配置成功后，Cherry Studio 会自动发现以下工具：

| 工具 | 描述 | 参数 |
|------|------|------|
| `send_template_sms` | 发送模板短信 | phone, template_id, params, signature, account, password |
| `query_balance` | 查询余额 | account, password |

## V2 API 重要说明

### 模板参数格式

V2 API 使用 JSON 数组格式传递模板参数：

```json
// 模板：尊敬的 {s}，恭喜您成功充值{s}元。
"params": [
  {"param1": "张三", "param2": "13"},
  {"param1": "李四", "param2": "88"}
]
```

- `param1` 对应第一个变量 `{s}`
- `param2` 对应第二个变量 `{s}`
- 多个对象对应多个手机号

### 手机号格式

- 单个手机号：`13800138000`
- 多个手机号：`13800138000,13900139000`（逗号分隔，最多 1000 个）

### 返回码

- `"000000"` 表示成功
- 其他返回码表示各种错误（见 README.md）

## 使用示例

### 在 Cherry Studio 中对话

你可以这样对 AI 说：

```
帮我发送一条验证码短信到 13800138000，模板 ID 是 1021143438，
参数是 param1=张三，param2=13，使用账号 N6000001 和密码 your_password
```

AI 会自动调用 `send_template_sms` 工具。

### 发送单条短信

```
发送模板短信：
- 手机号：13800138000
- 模板 ID：1021143438
- 参数：[{"param1": "张三", "param2": "13"}]
- 账号：N6000001
- 密码：your_password
```

### 发送多条短信

```
发送模板短信到 13800138000 和 13900139000：
- 模板 ID：1021143438
- 参数：[{"param1": "张三", "param2": "13"}, {"param1": "李四", "param2": "88"}]
- 账号：N6000001
- 密码：your_password
```

### 查看余额

```
帮我查询创蓝账户余额，账号是 N6000001，密码是 your_password
```

## 调试技巧

### 1. 检查 MCP 服务器状态

在 Cherry Studio 的 MCP Servers 列表中，确认创蓝 MCP Server 状态为绿色（已连接）。

### 2. 查看日志

启动时添加日志配置：
```bash
# .env 文件
LOG_LEVEL=DEBUG
```

### 3. 测试工具调用

在 Cherry Studio 中直接请求：
```
帮我查询一下账户余额
```

## 常见问题

### Q: 工具列表为空？
A: 确保 MCP Server 已正确配置并启动，检查日志输出。

### Q: 调用失败，提示认证错误？
A: 确认账号密码正确。API 账号格式应为 `N6000001` 这种形式，不是登录后台的账号。

### Q: 返回码 102 密码错？
A: 请确认使用的是 API 密码，不是登录密码。建议直接复制避免手动输入错误。

### Q: 返回码 129 JSON 格式错误？
A: 确保 templateParamJson 是正确的 JSON 数组格式，如：`[{"param1": "值 1"}]`

### Q: 如何在生产环境使用？
A: 建议每次调用时传入账号密码，不要在服务端存储客户凭证。

## 安全建议

1. **凭证管理**：每次调用时传入账号密码，服务端不存储
2. **环境变量**：敏感信息使用环境变量配置
3. **日志脱敏**：账号密码在日志中自动脱敏显示

## 更多信息

- [Cherry Studio 官方文档](https://cherry-ai.com/)
- [MCP 协议文档](https://modelcontextprotocol.io/)
- [创蓝 V2 API 文档](https://doc.chuanglan.com/document/HAQYSZKH9HT5Z50L/)
