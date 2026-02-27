"""
使用示例 - 基础用法
"""

import asyncio
import os

from dotenv import load_dotenv

from chuanglan_mcp import ChuanglanClient, settings

# 加载环境变量
load_dotenv()


async def main():
    """主函数"""
    # 创建客户端
    client = ChuanglanClient(settings)

    try:
        # 1. 查询余额
        print("=" * 50)
        print("1. 查询账户余额")
        print("=" * 50)

        balance = await client.query_balance()
        print(f"返回码：{balance.code}")
        print(f"消息：{balance.msg}")
        if balance.balance:
            print(f"账户余额：¥{balance.balance:.2f}")
        print()

        # 2. 发送模板短信
        print("=" * 50)
        print("2. 发送模板短信")
        print("=" * 50)

        result = await client.send_template_sms(
            phone="13800138000",
            template_id="TD20240101001",
            params={"code": "123456", "expire": "5"},
        )
        print(f"返回码：{result.code}")
        print(f"消息：{result.msg}")
        if result.task_id:
            print(f"任务 ID: {result.task_id}")
        print()

        # 3. 查询发送状态
        print("=" * 50)
        print("3. 查询发送状态")
        print("=" * 50)

        if result.task_id:
            status = await client.query_status(task_id=result.task_id)
            print(f"返回码：{status.code}")
            print(f"消息：{status.msg}")
            print(f"状态数量：{status.total}")
            for item in status.statuses:
                print(f"  - {item.phone}: {item.status}")
        print()

        print("=" * 50)
        print("完成")
        print("=" * 50)

    except Exception as e:
        print(f"错误：{e}")

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
