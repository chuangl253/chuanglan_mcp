# 部署指南

## 上架魔搭社区

### 1. 准备工作

#### 1.1 创建魔搭社区账号
访问 [魔搭社区](https://modelscope.cn/) 并注册账号

#### 1.2 准备项目文件
确保以下文件存在且内容正确：
- `README.md` - 项目说明
- `LICENSE` - 许可证
- `pyproject.toml` - 项目配置
- `requirements.txt` - 依赖列表
- `modelscope-card.yaml` - 模型卡片
- `src/chuanglan_mcp/` - 源代码目录

### 2. 构建 Python 包

```bash
# 安装构建工具
pip install build twine

# 构建包
python -m build

# 这将生成：
# - dist/chuanglan_mcp_server-1.0.0.tar.gz
# - dist/chuanglan_mcp_server-1.0.0-py3-none-any.whl
```

### 3. 发布到 PyPI（可选）

```bash
# 注册 PyPI 账号 (https://pypi.org/)

# 上传到 PyPI
twine upload dist/*

# 验证安装
pip install chuanglan-mcp-server
```

### 4. 创建魔搭社区模型

#### 4.1 登录魔搭社区
访问 https://modelscope.cn/

#### 4.2 创建新模型
1. 点击"创建模型"
2. 填写模型信息：
   - **模型名称**: chuanglan-mcp-server
   - **模型描述**: 创蓝 253 短信平台 MCP 服务器
   - **许可证**: MIT
   - **标签**: mcp, sms, chuanglan, 创蓝，短信，fastmcp

#### 4.3 上传文件

上传以下文件到魔搭社区仓库：

```
chuanglan-mcp-server/
├── src/
│   └── chuanglan_mcp/
│       ├── __init__.py
│       ├── __main__.py
│       ├── server.py
│       ├── client.py
│       ├── config.py
│       ├── models.py
│       └── exceptions.py
├── tests/
├── examples/
├── scripts/
├── README.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
├── setup.cfg
├── .env.example
├── .gitignore
└── modelscope-card.yaml
```

#### 4.4 使用 Git 上传

```bash
# 克隆魔搭社区仓库
git clone https://www.modelscope.cn/your-username/chuanglan-mcp-server.git
cd chuanglan-mcp-server

# 复制项目文件
cp -r /path/to/chuanglan-mcp/* .

# 提交并推送
git add .
git commit -m "Initial release: 创蓝 253 MCP Server v1.0.0"
git push
```

### 5. 填写模型详情

#### 5.1 模型卡片
`modelscope-card.yaml` 的内容将自动作为模型卡片

#### 5.2 使用示例
在模型页面添加使用示例：

```python
# 安装
pip install chuanglan-mcp-server

# 配置环境变量
export CHUANGLAN_ACCOUNT="your_account"
export CHUANGLAN_PASSWORD="your_password"

# 运行
chuanglan-mcp
```

### 6. 发布版本

#### 6.1 创建 Release
在魔搭社区创建版本标签：

```bash
git tag v1.0.0
git push origin v1.0.0
```

#### 6.2 发布说明
- **版本号**: v1.0.0
- **发布日期**: 2026-02-27
- **更新内容**:
  - 初始版本发布
  - 基于 FastMCP 框架构建
  - 支持模板短信发送
  - 支持余额查询
  - 支持状态报告查询
  - 完整的类型注解
  - 完善的错误处理
  - 完整的测试覆盖

### 7. 验证和测试

#### 7.1 验证安装
```bash
# 从魔搭社区下载
git clone https://www.modelscope.cn/your-username/chuanglan-mcp-server.git
cd chuanglan-mcp-server

# 安装依赖
pip install -e .

# 运行测试
python -m pytest tests/
```

#### 7.2 功能测试
```bash
# 配置环境变量
cp .env.example .env
# 编辑 .env 填入账号

# 运行示例
python examples/basic_usage.py
```

### 8. 推广和维护

#### 8.1 推广
- 在魔搭社区论坛发布介绍帖
- 分享到相关技术社区
- 编写使用教程

#### 8.2 维护
- 及时响应用户反馈
- 定期更新版本
- 修复 bug 和添加新功能

## 常见问题

### Q1: 审核不通过怎么办？
确保：
- 有完整的 README 文档
- 有明确的许可证
- 代码可以正常运行
- 没有敏感信息

### Q2: 如何更新版本？
```bash
# 修改版本号 (pyproject.toml 和 __init__.py)
# 提交更改
git add .
git commit -m "Update to v1.0.1"

# 创建新标签
git tag v1.0.1
git push origin v1.0.1
```

### Q3: 如何处理用户反馈？
- 在魔搭社区模型页面查看用户评论
- 及时回复并解决问题
- 将合理建议纳入更新计划

## 相关资源

- [魔搭社区文档](https://help.modelscope.cn/)
- [FastMCP 文档](https://github.com/jlowin/fastmcp)
- [创蓝 253 文档](https://doc.chuanglan.com/)

## 联系方式

- 技术支持：support@chuanglan.com
- 官方文档：https://doc.chuanglan.com/
