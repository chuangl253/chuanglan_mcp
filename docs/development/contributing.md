# 贡献指南

欢迎参与创蓝 253 MCP Server 项目的开发！

## 开发环境设置

### 1. 克隆仓库

```bash
git clone https://github.com/chuanglan/chuanglan-mcp.git
cd chuanglan-mcp
```

### 2. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### 3. 安装开发依赖

```bash
pip install -r requirements-dev.txt
pip install -e .
```

## 代码规范

### 代码风格

项目使用 Ruff 进行代码检查和格式化：

```bash
# 检查代码
ruff check src/ tests/

# 格式化代码
ruff format src/ tests/
```

### 类型注解

所有公共函数和类必须有完整的类型注解：

```python
from typing import Optional, List, Dict

async def send_template_sms(
    phone: str,
    template_id: str,
    params: Optional[List[Dict[str, str]]] = None,
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """发送模板短信

    Args:
        phone: 接收手机号
        template_id: 模板 ID
        params: 模板变量参数
        account: 创蓝 API 账号（可选）
        password: 创蓝 API 密码（可选）

    Returns:
        dict: 发送响应

    Raises:
        ChuanglanAuthError: 认证失败时抛出
    """
    ...
```

### 文档字符串

使用 Google 风格的 docstring：

```python
def query_balance(account: str, password: str) -> dict:
    """查询账户余额

    Args:
        account: 创蓝 API 账号
        password: 创蓝 API 密码

    Returns:
        dict: 包含余额信息的响应

    Raises:
        ChuanglanAuthError: 认证失败时抛出
    """
    ...
```

## 测试

### 运行测试

```bash
# 运行所有测试
pytest tests/

# 运行测试并生成覆盖率报告
pytest tests/ --cov=chuanglan_mcp --cov-report=html

# 运行特定测试文件
pytest tests/unit/test_client.py
```

### 编写测试

测试文件命名规范：`test_<module>.py`

```python
import pytest
from chuanglan_mcp.core import ChuanglanClient, Settings

class TestChuanglanClient:
    def test_init(self):
        settings = Settings()
        client = ChuanglanClient(settings)
        assert client.config == settings
```

## 提交规范

### Commit Message 格式

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 类型

- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 重构
- `test`: 测试相关
- `chore`: 构建/工具相关

### 示例

```
feat(sms): 添加批量发送短信功能

- 支持一次发送多个手机号
- 添加发送结果统计

Closes #123
```

## Pull Request 流程

1. Fork 仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: add AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 发布流程

### 版本号规范

遵循 [Semantic Versioning](https://semver.org/)：

- `MAJOR.MINOR.PATCH` (例如：1.0.0)
- MAJOR: 不兼容的 API 更改
- MINOR: 向后兼容的功能添加
- PATCH: 向后兼容的 Bug 修复

### 发布步骤

1. 更新版本号 (`src/chuanglan_mcp/__init__.py`)
2. 更新 CHANGELOG.md
3. 创建 Git 标签
4. 发布到 PyPI

## 问题反馈

遇到问题？请查看：

1. [README](../README.md) - 项目介绍和快速入门
2. [GitHub Issues](https://github.com/chuanglan/chuanglan-mcp/issues)

## 联系方式

- 技术支持：support@chuanglan.com
- GitHub Discussions: https://github.com/chuanglan/chuanglan-mcp/discussions
