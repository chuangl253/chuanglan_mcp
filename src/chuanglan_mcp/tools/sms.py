"""
短信工具

提供短信发送相关工具
"""

import logging
from typing import Optional, Dict

from ..client import ChuanglanClient
from ..models import SmsSendRequest
from ..exceptions import ChuanglanError
from .auth import create_client

logger = logging.getLogger(__name__)


async def send_template_sms(
    phone: str,
    template_id: str,
    params: Optional[Dict[str, str]] = None,
    extend: Optional[str] = None,
    batch_id: Optional[str] = None,
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """
    发送模板短信

    使用预设模板发送短信，支持变量替换。
    模板需要在创蓝平台提前创建并审核通过。

    Args:
        phone: 接收手机号，支持单个手机号或逗号分隔的多个手机号
        template_id: 模板 ID，需在创蓝平台提前创建并审核通过
        params: 模板变量参数，如：{"code": "123456"}
        extend: 扩展码，可选
        batch_id: 批次 ID，可选
        account: 创蓝 API 账号（必填）
        password: 创蓝 API 密码（必填）

    Returns:
        dict: 发送结果，包含 code、msg、task_id、success 字段

    Example:
        ```python
        result = await send_template_sms(
            phone="13800138000",
            template_id="TD20240101001",
            params={"code": "123456", "expire": "5"},
            account="your_account",
            password="your_password"
        )
        # 返回：{"code": "0", "msg": "发送成功", "task_id": "xxx", "success": true}
        ```
    """
    logger.info(f"Tool call: send_template_sms, phone: {phone}, template_id: {template_id}")

    # 验证账号密码
    if not account or not password:
        return {
            "code": "AUTH_REQUIRED",
            "msg": "必须传入 account 和 password 参数",
            "success": False,
        }

    try:
        # 验证参数
        request = SmsSendRequest(
            phone=phone,
            template_id=template_id,
            params=params,
            extend=extend,
            batch_id=batch_id,
        )

        # 创建客户端
        client = create_client(account, password)
        result = await client.send_template_sms(
            phone=request.phone,
            template_id=request.template_id,
            params=request.params,
            extend=request.extend,
            batch_id=request.batch_id,
        )

        logger.info(f"SMS sent successfully, task_id: {result.task_id}")
        return result.model_dump()

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        return {"code": "VALIDATION_ERROR", "msg": str(e), "success": False}

    except ChuanglanError as e:
        logger.error(f"Chuanglan error: {e}")
        return e.to_dict() | {"success": False}

    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return {"code": "UNKNOWN_ERROR", "msg": f"发送失败：{str(e)}", "success": False}


async def send_normal_sms(
    phone: str,
    content: str,
    sign: Optional[str] = None,
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """
    发送普通短信（兼容模式）

    直接发送短信内容，不依赖模板。
    注意：推荐使用 send_template_sms 以获得更好的效果。

    Args:
        phone: 接收手机号
        content: 短信内容
        sign: 短信签名，可选
        account: 创蓝 API 账号（必填）
        password: 创蓝 API 密码（必填）

    Returns:
        dict: 发送结果

    Example:
        ```python
        result = await send_normal_sms(
            phone="13800138000",
            content="您的验证码是 123456",
            sign="【公司名称】",
            account="your_account",
            password="your_password"
        )
        ```
    """
    logger.info(f"Tool call: send_normal_sms, phone: {phone}")

    # 验证账号密码
    if not account or not password:
        return {
            "code": "AUTH_REQUIRED",
            "msg": "必须传入 account 和 password 参数",
            "success": False,
        }

    # 普通短信通过模板短信接口发送，content 作为参数
    return await send_template_sms(
        phone=phone,
        template_id="DEFAULT",
        params={"content": content, "sign": sign} if sign else {"content": content},
        account=account,
        password=password,
    )
