# 测试指南

## 测试环境设置

### 安装测试依赖

```bash
pip install -r requirements-dev.txt
```

### 配置测试环境变量

```bash
# 测试环境配置
export CHUANGLAN_ACCOUNT=test_account
export CHUANGLAN_PASSWORD=test_password
export CHUANGLAN_SMS_URL=https://smssh-test.253.com/msg/sms/v2/tpl/send
```

## 运行测试

### 运行所有测试

```bash
pytest tests/
```

### 运行特定测试

```bash
# 运行单元测试
pytest tests/unit/

# 运行集成测试
pytest tests/integration/

# 运行特定测试文件
pytest tests/unit/test_client.py

# 运行特定测试函数
pytest tests/unit/test_client.py::test_send_template_sms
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
# tests/unit/test_models.py
from chuanglan_mcp.models import SmsSendRequest

def test_sms_request_validation():
    request = SmsSendRequest(
        phoneNumbers="13800138000",
        templateId="1020299641",
    )
    assert request.phone_numbers == "13800138000"
```

### 集成测试

测试模块间的集成：

```python
# tests/integration/test_api.py
import pytest
from chuanglan_mcp.tools import send_template_sms

@pytest.mark.asyncio
async def test_send_sms():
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

### 使用 pytest-mock

```python
import pytest
from chuanglan_mcp.core import ChuanglanClient

@pytest.mark.asyncio
async def test_client_with_mock(mocker):
    # Mock HTTP 客户端
    mock_client = mocker.AsyncMock()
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
           SmsSendRequest(phoneNumbers="invalid", templateId="123")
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
