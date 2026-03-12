"""
客户端和工具模块单元测试
"""

import pytest
import os
from unittest.mock import AsyncMock, patch, MagicMock

from chuanglan_mcp.core import ChuanglanClient, Settings
from chuanglan_mcp.core.exceptions import ChuanglanAuthError, ChuanglanApiError


# ==================== Settings 测试 ====================
# 注意：Settings 使用了 lru_cache，测试较复杂，主要测试核心功能

class TestSettings:
    """测试配置类"""

    def test_default_values(self):
        """测试默认配置值"""
        settings = Settings()
        assert "253.com" in settings.sms_url
        assert settings.request_timeout == 30


# ==================== ChuanglanClient 测试 ====================

@pytest.fixture
def test_settings(test_account, test_password):
    """测试配置"""
    return Settings(
        chuanglan_account=test_account,
        chuanglan_password=test_password,
    )


@pytest.fixture
def client(test_settings):
    """测试客户端"""
    return ChuanglanClient(test_settings)


class TestChuanglanClientInit:
    """测试客户端初始化"""

    def test_init_with_settings(self, test_settings):
        """测试使用配置初始化"""
        client = ChuanglanClient(test_settings)
        assert client.config == test_settings
        assert client._http_client is None

    def test_init_with_http_client(self, test_settings):
        """测试使用自定义 HTTP 客户端初始化"""
        mock_client = AsyncMock()
        client = ChuanglanClient(test_settings, http_client=mock_client)
        assert client._http_client == mock_client


class TestChuanglanClientHelpers:
    """测试客户端辅助方法"""

    def test_md5(self, client):
        """测试 MD5 加密"""
        result = client._md5("password")
        assert result == "5f4dcc3b5aa765d61d8327deb882cf99"
        assert len(result) == 32


class TestChuanglanClientResponseCodes:
    """测试响应码处理"""

    def test_check_response_code_success(self, client):
        """测试成功返回码"""
        client._check_response_code("000000")
        client._check_response_code("0")

    def test_check_response_code_auth_error(self, client):
        """测试认证错误"""
        for code in ["101", "102", "103", "117", "118", "119", "145"]:
            with pytest.raises(ChuanglanAuthError):
                client._check_response_code(code)

    def test_check_response_code_api_error(self, client):
        """测试 API 错误"""
        for code in ["104", "105", "106", "107", "108"]:
            with pytest.raises(ChuanglanApiError):
                client._check_response_code(code)

    def test_check_response_code_unknown(self, client):
        """测试未知错误码"""
        with pytest.raises(ChuanglanApiError):
            client._check_response_code("999999")


class TestChuanglanClientSendSms:
    """测试短信发送"""

    @pytest.mark.asyncio
    async def test_send_template_sms_success(self, client, sample_phone, sample_template_id):
        """测试发送模板短信成功"""
        mock_response = {
            "code": "000000",
            "msg": "发送成功",
            "msgId": "test_msg_id",
            "successNum": "1",
            "failNum": "0",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.send_template_sms(
                phone_numbers=sample_phone,
                template_id=sample_template_id,
            )

            assert result.success is True
            assert result.code == "000000"
            assert result.msg_id == "test_msg_id"
            assert result.success_num == 1

    @pytest.mark.asyncio
    async def test_send_template_sms_with_params(self, client, sample_phone, sample_template_id, sample_params):
        """测试发送带参数的模板短信"""
        mock_response = {
            "code": "000000",
            "msg": "发送成功",
            "msgId": "test_msg_id",
            "successNum": "1",
            "failNum": "0",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.send_template_sms(
                phone_numbers=sample_phone,
                template_id=sample_template_id,
                template_param_json=[sample_params],
                signature="【测试签名】",
            )

            assert result.success is True

    @pytest.mark.asyncio
    async def test_send_template_sms_auth_error(self, client, sample_phone, sample_template_id):
        """测试认证错误"""
        mock_response = {"code": "102", "msg": "密码错误"}

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            with pytest.raises(ChuanglanAuthError):
                await client.send_template_sms(
                    phone_numbers=sample_phone,
                    template_id=sample_template_id,
                )

    @pytest.mark.asyncio
    async def test_send_template_sms_api_error(self, client, sample_phone, sample_template_id):
        """测试 API 错误"""
        mock_response = {"code": "104", "msg": "系统忙"}

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            with pytest.raises(ChuanglanApiError):
                await client.send_template_sms(
                    phone_numbers=sample_phone,
                    template_id=sample_template_id,
                )


class TestChuanglanClientQueryBalance:
    """测试余额查询"""

    @pytest.mark.asyncio
    async def test_query_balance_success(self, client):
        """测试查询余额成功"""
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

            assert result.success is True
            assert result.code == "0"
            assert result.balance == 1000.50

    @pytest.mark.asyncio
    async def test_query_balance_zero(self, client):
        """测试余额为零"""
        mock_response = {
            "code": "0",
            "msg": "查询成功",
            "balance": "0",
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.query_balance()

            assert result.success is True
            assert result.balance == 0

    @pytest.mark.asyncio
    async def test_query_balance_auth_error(self, client):
        """测试认证错误"""
        mock_response = {"code": "102", "msg": "密码错误"}

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            with pytest.raises(ChuanglanAuthError):
                await client.query_balance()


class TestChuanglanClientQueryStatus:
    """测试状态查询"""

    @pytest.mark.asyncio
    async def test_query_status_success(self, client):
        """测试查询状态成功"""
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

            assert result.success is True
            assert len(result.statuses) == 1
            assert result.statuses[0].phone == "13800138000"
            assert result.statuses[0].status == "DELIVRD"

    @pytest.mark.asyncio
    async def test_query_status_with_time_range(self, client):
        """测试带时间范围查询"""
        mock_response = {
            "code": "0",
            "msg": "查询成功",
            "status": [],
        }

        with patch.object(
            client,
            "_request",
            new_callable=AsyncMock,
            return_value=mock_response,
        ):
            result = await client.query_status(
                task_id="test_task_id",
                start_time="2024-01-01 00:00:00",
                end_time="2024-01-01 23:59:59",
                page=1,
                page_size=20,
            )

            assert result.success is True


class TestChuanglanClientClose:
    """测试客户端关闭"""

    @pytest.mark.asyncio
    async def test_close(self, client):
        """测试关闭客户端"""
        client._http_client = AsyncMock()
        await client.close()
        assert client._http_client is None


# ==================== Tools 测试 ====================

class TestToolsCredentials:
    """测试凭证获取"""

    def test_get_credentials_sms_with_params(self):
        """测试短信工具的凭证获取（传入参数）"""
        from chuanglan_mcp.tools.sms import _get_credentials

        account, password = _get_credentials("user_account", "user_password")
        assert account == "user_account"
        assert password == "user_password"

    def test_get_credentials_sms_with_env(self):
        """测试短信工具的凭证获取（使用环境变量）"""
        from chuanglan_mcp.tools.sms import _get_credentials, settings

        # 保存原值
        orig_account = settings.chuanglan_account
        orig_password = settings.chuanglan_password

        try:
            # 设置测试值
            settings.chuanglan_account = "env_account"
            settings.chuanglan_password = "env_password"

            account, password = _get_credentials(None, None)
            assert account == "env_account"
            assert password == "env_password"
        finally:
            # 恢复原值
            settings.chuanglan_account = orig_account
            settings.chuanglan_password = orig_password

    def test_get_credentials_sms_error(self):
        """测试短信工具的凭证获取（无凭证）"""
        from chuanglan_mcp.tools.sms import _get_credentials, settings

        # 保存原值
        orig_account = settings.chuanglan_account
        orig_password = settings.chuanglan_password

        try:
            # 清空
            settings.chuanglan_account = None
            settings.chuanglan_password = None

            with pytest.raises(ValueError, match="必须传入 account"):
                _get_credentials(None, None)
        finally:
            # 恢复原值
            settings.chuanglan_account = orig_account
            settings.chuanglan_password = orig_password

    def test_get_credentials_balance_with_params(self):
        """测试余额工具的凭证获取（传入参数）"""
        from chuanglan_mcp.tools.balance import _get_credentials

        account, password = _get_credentials("user_account", "user_password")
        assert account == "user_account"
        assert password == "user_password"


class TestToolsMaskAccount:
    """测试账号脱敏"""

    def test_mask_account_long(self):
        """测试长账号脱敏"""
        from chuanglan_mcp.tools.sms import _mask_account

        result = _mask_account("N6000001")
        assert result == "N600****"

    def test_mask_account_short(self):
        """测试短账号脱敏"""
        from chuanglan_mcp.tools.sms import _mask_account

        result = _mask_account("N1")
        assert result == "N****"

    def test_mask_account_empty(self):
        """测试空账号脱敏"""
        from chuanglan_mcp.tools.sms import _mask_account

        result = _mask_account("")
        assert result == "***"


class TestToolsCreateClient:
    """测试客户端创建"""

    def test_create_client_sms_with_credentials(self, test_account, test_password):
        """测试短信工具创建客户端（有凭证）"""
        from chuanglan_mcp.tools.sms import create_client, settings

        # 保存原值
        orig_account = settings.chuanglan_account
        orig_password = settings.chuanglan_password

        try:
            settings.chuanglan_account = test_account
            settings.chuanglan_password = test_password

            client = create_client()
            assert isinstance(client, ChuanglanClient)
            assert client.config.chuanglan_account == test_account
        finally:
            settings.chuanglan_account = orig_account
            settings.chuanglan_password = orig_password

    def test_create_client_sms_with_params(self, test_account, test_password):
        """测试短信工具创建客户端（传入参数）"""
        from chuanglan_mcp.tools.sms import create_client

        client = create_client(test_account, test_password)
        assert isinstance(client, ChuanglanClient)
        assert client.config.chuanglan_account == test_account