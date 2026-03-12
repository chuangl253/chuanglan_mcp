"""
模型测试
"""

import pytest
from pydantic import ValidationError

from chuanglan_mcp.models import (
    SmsSendRequest,
    StatusRequest,
    SmsResponse,
    BalanceResponse,
)


class TestSmsSendRequest:
    """测试短信发送请求模型"""

    def test_valid_request(self, sample_phone, sample_template_id):
        """测试有效的请求"""
        request = SmsSendRequest(
            phoneNumbers=sample_phone,
            templateId=sample_template_id,
        )
        assert request.phone_numbers == sample_phone
        assert request.template_id == sample_template_id
        assert request.template_param_json is None

    def test_with_params(self, sample_phone, sample_template_id, sample_params):
        """测试带参数的请求"""
        request = SmsSendRequest(
            phoneNumbers=sample_phone,
            templateId=sample_template_id,
            templateParamJson=[sample_params],
        )
        assert request.template_param_json == [sample_params]

    def test_multiple_phones(self, sample_template_id):
        """测试多个手机号"""
        phones = "13800138000,13900139000,13700137000"
        request = SmsSendRequest(
            phoneNumbers=phones,
            templateId=sample_template_id,
        )
        assert request.phone_numbers == phones

    def test_invalid_phone_format(self, sample_template_id):
        """测试无效手机号格式"""
        with pytest.raises(ValidationError):
            SmsSendRequest(
                phoneNumbers="invalid",
                templateId=sample_template_id,
            )

    def test_phone_with_letters(self, sample_template_id):
        """测试手机号包含字母"""
        with pytest.raises(ValidationError):
            SmsSendRequest(
                phoneNumbers="1380013800a",
                templateId=sample_template_id,
            )

    def test_phone_too_short(self, sample_template_id):
        """测试手机号太短"""
        with pytest.raises(ValidationError):
            SmsSendRequest(
                phoneNumbers="1380013800",
                templateId=sample_template_id,
            )

    def test_template_id_required(self, sample_phone):
        """测试模板 ID 必填"""
        with pytest.raises(ValidationError):
            SmsSendRequest(
                phoneNumbers=sample_phone,
            )


class TestStatusRequest:
    """测试状态查询请求模型"""

    def test_valid_request(self):
        """测试有效的请求"""
        request = StatusRequest(
            taskId="test_task_id",
            account="test",
            password="test",
        )
        assert request.task_id == "test_task_id"
        assert request.page == 1
        assert request.page_size == 50

    def test_with_time_range(self):
        """测试带时间范围的请求"""
        request = StatusRequest(
            taskId="test_task_id",
            account="test",
            password="test",
            startTime="2024-01-01 00:00:00",
            endTime="2024-01-01 23:59:59",
        )
        assert request.start_time == "2024-01-01 00:00:00"
        assert request.end_time == "2024-01-01 23:59:59"

    def test_invalid_time_format(self):
        """测试无效时间格式"""
        with pytest.raises(ValidationError):
            StatusRequest(
                taskId="test_task_id",
                account="test",
                password="test",
                startTime="2024/01/01",
            )

    def test_page_validation(self):
        """测试页码验证"""
        with pytest.raises(ValidationError):
            StatusRequest(
                taskId="test_task_id",
                account="test",
                password="test",
                page=0,
            )

    def test_page_size_validation(self):
        """测试每页数量验证"""
        with pytest.raises(ValidationError):
            StatusRequest(
                taskId="test_task_id",
                account="test",
                password="test",
                page_size=101,
            )


class TestSmsResponse:
    """测试短信响应模型"""

    def test_success_response(self):
        """测试成功响应"""
        response = SmsResponse(
            code="000000",
            msg="发送成功",
            msg_id="test_msg_id",
        )
        assert response.success is True
        assert response.msg_id == "test_msg_id"

    def test_error_response(self):
        """测试失败响应"""
        response = SmsResponse(
            code="102",
            msg="密码错误",
        )
        assert response.success is False
        assert response.msg_id is None


class TestBalanceResponse:
    """测试余额响应模型"""

    def test_with_balance(self):
        """测试有余额"""
        response = BalanceResponse(
            code="0",
            msg="查询成功",
            balance=1000.50,
        )
        assert response.success is True
        assert response.balance == 1000.50

    def test_no_balance(self):
        """测试无余额"""
        response = BalanceResponse(
            code="106",
            msg="账户余额不足",
            balance=0,
        )
        assert response.success is False
