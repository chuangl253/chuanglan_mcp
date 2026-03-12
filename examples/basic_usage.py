"""
使用示例 - 基础用法
"""

import asyncio
import os
import sys

# 设置控制台输出为 UTF-8 编码
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# 重要：在导入 chuanglan_mcp 之前先加载 .env 文件
# 因为 chuanglan_mcp 在导入时就会读取配置

# 获取项目根目录
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(project_root, ".env")

# 加载环境变量
from dotenv import load_dotenv
load_dotenv(env_path, override=True)  # override=True 强制覆盖已存在的环境变量

# 添加 src 到路径
sys.path.insert(0, os.path.join(project_root, "src"))

from chuanglan_mcp import ChuanglanClient, settings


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
            print(f"账户余额：CNY {balance.balance:.2f}")
        print()

        # 2. 发送模板短信
        print("=" * 50)
        print("2. 发送模板短信")
        print("=" * 50)

        # V2 API 参数说明：
        # - phone_numbers: 手机号
        # - template_id: 模板 ID
        # - template_param_json: 模板变量参数，JSON 数组格式
        result = await client.send_template_sms(
            phone_numbers="13800138000",
            template_id="1020299641",  # 请替换为你的实际模板 ID
        )
        print(f"返回码：{result.code}")
        print(f"消息：{result.msg}")
        if result.msg_id:
            print(f"消息 ID: {result.msg_id}")
        print(f"成功数量：{result.success_num}")
        print(f"失败数量：{result.fail_num}")
        print()

        # 3. 查询发送状态
        print("=" * 50)
        print("3. 查询发送状态")
        print("=" * 50)

        if result.msg_id:
            status = await client.query_status(task_id=result.msg_id)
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
