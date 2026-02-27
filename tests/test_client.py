"""
客户端测试
"""

import pytest
from unittest.mock import AsyncMock, patch

from chuanglan_mcp.client import ChuanglanClient
from chuanglan_mcp.config import Settings
from chuanglan_mcp.exceptions import ChuanglanAuthError, ChuanglanApiError


@pytest.fixture
def test_settings():
    """测试配置"""
    return Settings(
        chuanglan_account="test_account",
        chuanglan_password="test_password",
    )


@pytest.fixture
def client(test_settings):
    """测试客户端"""
    return ChuanglanClient(test_settings)


class TestChuanglanClient:
    """测试创蓝客户端"""

    def test_init(self, test_settings):
        """测试初始化"""
        client = ChuanglanClient(test_settings)
        assert client.config == test_settings
        assert client._http_client is None

    def test_check_response_code_success(self, client):
        """测试成功返回码"""
        # 不应该抛出异常
        client._check_response_code("0")

    def test_check_response_code_auth_error(self, client):
        """测试认证错误"""
        with pytest.raises(ChuanglanAuthError):
            client._check_response_code("102")

    def test_check_response_code_api_error(self, client):
        """测试 API 错误"""
        with pytest.raises(ChuanglanApiError):
            client._check_response_code("204")

    @pytest.mark.asyncio
    async def test_close(self, client):
        """测试关闭"""
        client._http_client = AsyncMock()
        await client.close()
        assert client._http_client is None

    @pytest.mark.asyncio
    async def test_query_balance_mock(self, client):
        """测试查询余额（模拟）"""
        mock_response = {
            "code": "0",
            "msg": "查询成功",
            "balance": "1000.50",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.query_balance()

            assert result.code == "0"
            assert result.success is True
            assert result.balance == 1000.50

    @pytest.mark.asyncio
    async def test_send_template_sms_mock(self, client, sample_phone, sample_template_id):
        """测试发送模板短信（模拟）"""
        mock_response = {
            "code": "0",
            "msg": "发送成功",
            "taskId": "test_task_id",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.send_template_sms(
                phone=sample_phone,
                template_id=sample_template_id,
                params={"code": "123456"},
            )

            assert result.code == "0"
            assert result.success is True
            assert result.task_id == "test_task_id"

    @pytest.mark.asyncio
    async def test_send_sms_auth_error(self, client, sample_phone, sample_template_id):
        """测试认证错误"""
        mock_response = {
            "code": "102",
            "msg": "密码错误",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            with pytest.raises(ChuanglanAuthError):
                await client.send_template_sms(
                    phone=sample_phone,
                    template_id=sample_template_id,
                )

    @pytest.mark.asyncio
    async def test_query_status_mock(self, client):
        """测试查询状态（模拟）"""
        mock_response = {
            "code": "0",
            "msg": "查询成功",
            "status": [
                {
                    "phone": "13800138000",
                    "status": "DELIVRD",
                    "sendTime": "2024-01-01 10:00:00",
                    "receiveTime": "2024-01-01 10:00:01",
                }
            ],
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.query_status(task_id="test_task_id")

            assert result.code == "0"
            assert result.success is True
            assert len(result.statuses) == 1
            assert result.statuses[0].phone == "13800138000"
