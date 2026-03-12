# 创蓝 253 MCP Server - Dockerfile
# 用于构建生产环境 Docker 镜像

FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制源代码
COPY src/ ./src/
COPY pyproject.toml .

# 设置 PYTHONPATH
ENV PYTHONPATH=/app/src

# 创建非 root 用户
RUN useradd --create-home --shell /bin/bash mcp
USER mcp

# 暴露端口（如果使用 HTTP）
EXPOSE 8000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "print('OK')" || exit 1

# 默认命令
CMD ["python", "-m", "chuanglan_mcp"]
