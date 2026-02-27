"""
pytest 测试配置
"""

import pytest
from dotenv import load_dotenv

# 加载测试环境变量
load_dotenv(".env.test", verbose=True)


@pytest.fixture(scope="session")
def anyio_backend():
    """配置 anyio 后端为 asyncio"""
    return "asyncio"


@pytest.fixture
def sample_phone():
    """测试手机号"""
    return "13800138000"


@pytest.fixture
def sample_template_id():
    """测试模板 ID"""
    return "TD20240101001"


@pytest.fixture
def sample_params():
    """测试模板参数"""
    return {"code": "888888", "expire": "5"}
