# 测试指南

## 测试环境设置

### 安装测试依赖

```bash
pip install -r requirements-dev.txt
```

### 配置测试环境变量

```bash
# 测试环境配置（测试时会清空这些变量）
export CHUANGLAN_ACCOUNT=test_account
export CHUANGLAN_PASSWORD=test_password
```

## 运行测试

### 运行所有测试

```bash
pytest tests/
```

### 运行特定测试

```bash
# 运行特定测试文件
pytest tests/test_client.py

# 运行特定测试类
pytest tests/test_client.py::TestChuanglanClientInit

# 运行特定测试函数
pytest tests/test_client.py::TestChuanglanClientInit::test_init_with_settings
```

### 生成覆盖率报告

```bash
# 生成 HTML 报告
pytest tests/ --cov=chuanglan_mcp --cov-report=html

# 生成终端报告
pytest tests/ --cov=chuanglan_mcp

# 生成 XML 报告 (CI/CD 使用)
pytest tests/ --cov=chuanglan_mcp --cov-report=xml
```

## 测试类型

### 单元测试

测试单个函数或类的功能：

```python
# tests/test_client.py
from chuanglan_mcp.core import Settings

def test_default_values():
    settings = Settings()
    assert "253.com" in settings.sms_url
    assert settings.request_timeout == 30
```

### 异步测试

```python
# tests/test_client.py
import pytest
from chuanglan_mcp.tools import send_template_sms

@pytest.mark.asyncio
async def test_send_template_sms():
    result = await send_template_sms(
        phone="13800138000",
        template_id="1020299641",
        params=[{"param1": "test"}],
        account="test_account",
        password="test_password"
    )
    assert result["success"] is True
```

## Mock 测试

### 使用 unittest.mock

```python
import pytest
from unittest.mock import AsyncMock, patch
from chuanglan_mcp.core import ChuanglanClient

@pytest.mark.asyncio
async def test_client_with_mock():
    # Mock HTTP 客户端
    mock_client = AsyncMock()
    mock_client.request.return_value = {"code": "000000"}

    client = ChuanglanClient(settings, http_client=mock_client)
    result = await client.send_template_sms(
        phone_numbers="13800138000",
        template_id="1020299641"
    )

    assert result.success is True
```

## CI/CD 集成

### GitHub Actions

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]

    steps:
      - uses: actions/checkout@v3
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: pip install -r requirements-dev.txt
      - name: Run tests
        run: pytest tests/ --cov=chuanglan_mcp
```

## 测试最佳实践

1. **测试命名**: 使用描述性的测试函数名
   ```python
   def test_send_template_sms_with_valid_params():
       ...
   ```

2. **测试隔离**: 每个测试应该是独立的
   ```python
   @pytest.fixture
   def client():
       # 每个测试使用新的客户端实例
       return ChuanglanClient(settings)
   ```

3. **测试数据**: 使用 fixture 管理测试数据
   ```python
   @pytest.fixture
   def valid_phone_number():
       return "13800138000"
   ```

4. **异常测试**: 测试异常情况
   ```python
   def test_invalid_phone_number():
       with pytest.raises(ValueError):
           SmsSendRequest(phone_numbers="invalid", template_id="123")
   ```

## 常见问题

### Q: 如何跳过需要真实 API 的测试？

```python
@pytest.mark.skip(reason="需要真实 API 密钥")
def test_real_api_call():
    ...
```

### Q: 如何标记慢测试？

```python
@pytest.mark.slow
def test_slow_operation():
    ...
```

运行测试时跳过慢测试：

```bash
pytest -m "not slow"
```

### Q: 如何测试异步函数？

使用 `@pytest.mark.asyncio` 标记：

```python
@pytest.mark.asyncio
async def test_async_function():
    result = await some_async_function()
    assert result is not None
```
