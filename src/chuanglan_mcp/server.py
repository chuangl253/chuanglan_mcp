"""
MCP 服务器入口

基于 FastMCP 框架构建 MCP 服务器
提供短信发送、余额查询、状态查询等工具

多租户模式：每次工具调用都必须传入 account 和 password 参数
"""

import logging

from fastmcp import FastMCP

# 支持相对导入和绝对导入两种模式
try:
    from .config import settings
    from .tools import (
        send_template_sms,
        send_normal_sms,
        query_balance,
        query_status,
        configure_account,
    )
except ImportError:
    from config import settings
    from tools import (
        send_template_sms,
        send_normal_sms,
        query_balance,
        query_status,
        configure_account,
    )

# 配置日志
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# 初始化 MCP 服务器
mcp = FastMCP(
    name="chuanglan-mcp",
    version="1.0.0",
)

# 注册工具
mcp.tool()(send_template_sms)
mcp.tool()(query_balance)
mcp.tool()(query_status)
mcp.tool()(send_normal_sms)
mcp.tool()(configure_account)


def main() -> None:
    """
    启动 MCP 服务器

    多租户模式说明：
    - 本服务器不支持默认账号密码
    - 每次工具调用都必须传入 account 和 password 参数
    - 确保每个客户使用自己的创蓝账号
    """
    logger.info(f"Starting Chuanglan MCP Server v{mcp.version}")
    logger.info("Multi-tenant mode: account/password required for each tool call")

    # 运行服务器
    mcp.run()


if __name__ == "__main__":
    main()
