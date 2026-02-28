"""
余额查询工具

提供账户余额查询功能
"""

import logging
from typing import Optional

from ..client import ChuanglanClient
from ..exceptions import ChuanglanError
from .auth import create_client

logger = logging.getLogger(__name__)


async def query_balance(
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """
    查询账户余额

    查看当前账户剩余金额。

    Args:
        account: 创蓝 API 账号（必填）
        password: 创蓝 API 密码（必填）

    Returns:
        dict: 查询结果，包含 code、msg、balance、success 字段

    Example:
        ```python
        result = await query_balance(
            account="your_account",
            password="your_password"
        )
        # 返回：{"code": "0", "msg": "查询成功", "balance": 1000.50, "success": true}
        ```
    """
    logger.info("Tool call: query_balance")

    # 验证账号密码
    if not account or not password:
        return {
            "code": "AUTH_REQUIRED",
            "msg": "必须传入 account 和 password 参数",
            "success": False,
        }

    try:
        # 创建客户端
        client = create_client(account, password)
        result = await client.query_balance()

        logger.info(f"Balance queried successfully: {result.balance}")
        return result.model_dump()

    except ChuanglanError as e:
        logger.error(f"Chuanglan error: {e}")
        return e.to_dict() | {"success": False}

    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return {"code": "UNKNOWN_ERROR", "msg": f"查询失败：{str(e)}", "success": False}
