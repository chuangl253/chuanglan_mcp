"""
认证工具

提供账号验证和客户端创建功能
"""

import logging
from typing import Optional, Dict

from ..client import ChuanglanClient
from ..config import Settings
from ..exceptions import ChuanglanError

logger = logging.getLogger(__name__)


def create_client(account: str, password: str) -> ChuanglanClient:
    """
    创建 API 客户端

    Args:
        account: 创蓝 API 账号
        password: 创蓝 API 密码

    Returns:
        ChuanglanClient: API 客户端实例

    Raises:
        ValueError: 账号密码为空时抛出
    """
    if not account or not password:
        raise ValueError("账号和密码不能为空")

    # 获取基础配置
    base_settings = Settings()

    # 创建带账号密码的配置
    config = Settings.model_validate({
        **base_settings.model_dump(),
        "chuanglan_account": account,
        "chuanglan_password": password,
    })

    return ChuanglanClient(config)


async def configure_account(
    account: str,
    password: str,
) -> dict:
    """
    配置并验证创蓝账号

    调用此工具验证账号密码是否有效（通过查询余额来验证）。
    注意：此工具仅用于验证，不会保存会话状态。
    每次调用其他工具时都需要传入账号密码。

    Args:
        account: 创蓝 API 账号
        password: 创蓝 API 密码

    Returns:
        dict: 验证结果，包含 success、code、msg、balance 字段

    Example:
        ```python
        result = await configure_account(
            account="your_account",
            password="your_password"
        )
        # 返回：{"success": True, "code": "0", "msg": "验证成功", "balance": 100.50}
        ```
    """
    logger.info(f"Tool call: configure_account, account: {account[:4]}****")

    try:
        # 创建客户端并验证
        client = create_client(account, password)
        balance_result = await client.query_balance()

        if balance_result.success:
            logger.info(f"Account verified successfully: {account[:4]}****")
            return {
                "success": True,
                "code": "0",
                "msg": "账号验证成功",
                "account": f"{account[:4]}****",
                "balance": balance_result.balance,
            }
        else:
            return {
                "success": False,
                "code": balance_result.code,
                "msg": f"账号验证失败：{balance_result.msg}",
            }

    except ChuanglanError as e:
        logger.error(f"Chuanglan error during verification: {e}")
        return e.to_dict() | {"success": False}

    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return {"code": "UNKNOWN_ERROR", "msg": f"验证失败：{str(e)}", "success": False}
