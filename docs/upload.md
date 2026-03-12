只针对win环境
需要安装包管理工具 uv
winget install uv
指定python版本
uv python pin 3.10
安装构建工具
uv add build twine
构建您的Python包
uv add build
uv run -m build

上传python包
uv run -m twine upload dist/***.whl
测试包是否正常
npx @modelcontextprotocol/inspector "uvx --from chuanglan-mcp-server chuanglan-mcp"


{
"mcpServers": {
"chuanglan-mcp-server": {
"command": "uvx --from chuanglan-mcp-server chuanglan-mcp",
"args": [
"chuanglan-mcp"
]
}
}
}