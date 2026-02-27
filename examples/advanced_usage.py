"""
使用示例 - 高级用法

演示错误处理、批量发送等高级功能
"""

import asyncio
import logging

from dotenv import load_dotenv

from chuanglan_mcp import (
    ChuanglanClient,
    settings,
    ChuanglanAuthError,
    ChuanglanApiError,
    ChuanglanNetworkError,
)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

load_dotenv()


async def send_with_retry(client: ChuanglanClient, phone: str, template_id: str, params: dict):
    """
    带重试的短信发送

    Args:
        client: API 客户端
        phone: 手机号
        template_id: 模板 ID
        params: 模板参数
    """
    max_retries = 3
    retry_count = 0

    while retry_count < max_retries:
        try:
            result = await client.send_template_sms(
                phone=phone,
                template_id=template_id,
                params=params,
            )
            return result

        except ChuanglanAuthError as e:
            # 认证错误，不需要重试
            logger.error(f"认证失败：{e}")
            raise

        except ChuanglanApiError as e:
            # API 业务错误，根据错误类型决定是否重试
            if e.code in ("301", "302", "402"):
                # 系统异常或频率过高，可以重试
                retry_count += 1
                logger.warning(f"发送失败，正在重试 ({retry_count}/{max_retries}): {e}")
                await asyncio.sleep(1 * retry_count)  # 递增延迟
            else:
                # 其他错误，不需要重试
                logger.error(f"API 错误：{e}")
                raise

        except ChuanglanNetworkError as e:
            # 网络错误，可以重试
            retry_count += 1
            logger.warning(f"网络错误，正在重试 ({retry_count}/{max_retries}): {e}")
            await asyncio.sleep(1 * retry_count)

        except Exception as e:
            logger.error(f"未知错误：{e}")
            raise

    raise Exception(f"发送失败，已达到最大重试次数 {max_retries}")


async def batch_send(client: ChuanglanClient, phone_list: list[str], template_id: str, params: dict):
    """
    批量发送短信

    Args:
        client: API 客户端
        phone_list: 手机号列表
        template_id: 模板 ID
        params: 模板参数
    """
    results = []

    for i, phone in enumerate(phone_list, 1):
        logger.info(f"发送 {i}/{len(phone_list)}: {phone}")

        try:
            result = await send_with_retry(client, phone, template_id, params)
            results.append(
                {
                    "phone": phone,
                    "success": result.success,
                    "task_id": result.task_id,
                    "error": None,
                }
            )
        except Exception as e:
            results.append(
                {
                    "phone": phone,
                    "success": False,
                    "task_id": None,
                    "error": str(e),
                }
            )

        # 避免发送过快
        if i < len(phone_list):
            await asyncio.sleep(0.1)

    return results


async def main():
    """主函数"""
    client = ChuanglanClient(settings)

    try:
        # 示例 1: 带重试发送
        print("=" * 50)
        print("示例 1: 带重试发送")
        print("=" * 50)

        result = await send_with_retry(
            client,
            phone="13800138000",
            template_id="TD20240101001",
            params={"code": "888888"},
        )
        print(f"结果：{result.code} - {result.msg}")
        print()

        # 示例 2: 批量发送
        print("=" * 50)
        print("示例 2: 批量发送")
        print("=" * 50)

        phone_list = [
            "13800138000",
            "13900139000",
            "13700137000",
        ]

        results = await batch_send(
            client,
            phone_list=phone_list,
            template_id="TD20240101001",
            params={"code": "666666"},
        )

        print("\n批量发送结果:")
        for r in results:
            status = "成功" if r["success"] else f"失败：{r['error']}"
            print(f"  {r['phone']}: {status}")
        print()

        print("=" * 50)
        print("完成")
        print("=" * 50)

    except Exception as e:
        logger.error(f"错误：{e}", exc_info=True)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
