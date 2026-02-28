"""
状态查询工具

提供短信发送状态查询功能
"""

import logging
from typing import Optional

from ..client import ChuanglanClient
from ..models import SmsStatusRequest
from ..exceptions import ChuanglanError
from .auth import create_client

logger = logging.getLogger(__name__)


async def query_status(
    task_id: str,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    page: int = 1,
    page_size: int = 50,
    account: Optional[str] = None,
    password: Optional[str] = None,
) -> dict:
    """
    查询短信发送状态

    查看短信是否成功送达，支持按时间范围查询。

    Args:
        task_id: 任务 ID，发送短信时返回
        start_time: 开始时间，格式：yyyy-MM-dd HH:mm:ss
        end_time: 结束时间，格式：yyyy-MM-dd HH:mm:ss
        page: 页码，默认 1
        page_size: 每页数量，默认 50
        account: 创蓝 API 账号（必填）
        password: 创蓝 API 密码（必填）

    Returns:
        dict: 查询结果，包含 code、msg、statuses、total、page、page_size、success 字段

    Example:
        ```python
        result = await query_status(
            task_id="xxx",
            start_time="2024-01-01 00:00:00",
            end_time="2024-01-01 23:59:59",
            account="your_account",
            password="your_password"
        )
        # 返回：{"code": "0", "msg": "查询成功", "statuses": [...], "success": true}
        ```
    """
    logger.info(f"Tool call: query_status, task_id: {task_id}")

    # 验证账号密码
    if not account or not password:
        return {
            "code": "AUTH_REQUIRED",
            "msg": "必须传入 account 和 password 参数",
            "success": False,
        }

    try:
        # 验证参数
        request = SmsStatusRequest(
            task_id=task_id,
            start_time=start_time,
            end_time=end_time,
            page=page,
            page_size=page_size,
        )

        # 创建客户端
        client = create_client(account, password)
        result = await client.query_status(
            task_id=request.task_id,
            start_time=request.start_time,
            end_time=request.end_time,
            page=request.page,
            page_size=request.page_size,
        )

        logger.info(f"Status queried successfully, total: {result.total}")
        return result.model_dump()

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        return {"code": "VALIDATION_ERROR", "msg": str(e), "success": False}

    except ChuanglanError as e:
        logger.error(f"Chuanglan error: {e}")
        return e.to_dict() | {"success": False}

    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return {"code": "UNKNOWN_ERROR", "msg": f"查询失败：{str(e)}", "success": False}
