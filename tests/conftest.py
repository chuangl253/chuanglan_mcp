"""
pytest 测试配置
"""

import pytest
import sys
import os

# 添加 src 目录到 Python 路径，解决导入问题
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

# 清除环境变量避免影响测试
os.environ.pop('CHUANGLAN_ACCOUNT', None)
os.environ.pop('CHUANGLAN_PASSWORD', None)

# 加载测试环境变量
from dotenv import load_dotenv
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


@pytest.fixture
def test_account():
    """测试账号"""
    return "test_account"


@pytest.fixture
def test_password():
    """测试密码"""
    return "test_password"
