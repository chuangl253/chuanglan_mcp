# Docker 部署指南

本文介绍如何使用 Docker 容器化部署创蓝 253 MCP Server。

## 前置要求

- Docker >= 20.10
- Docker Compose >= 2.0（可选）

## 方式一：单租户模式部署

### 1. 使用环境变量运行

```bash
docker run -d \
  --name chuanglan-mcp \
  -e CHUANGLAN_ACCOUNT=your_account \
  -e CHUANGLAN_PASSWORD=your_password \
  -e CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send \
  -p 8000:8000 \
  ghcr.io/chuanglan/chuanglan-mcp:latest
```

### 2. 使用 Docker Compose

创建 `docker-compose.yml`：

```yaml
version: '3.8'

services:
  chuanglan-mcp:
    image: ghcr.io/chuanglan/chuanglan-mcp:latest
    container_name: chuanglan-mcp
    environment:
      - CHUANGLAN_ACCOUNT=${CHUANGLAN_ACCOUNT}
      - CHUANGLAN_PASSWORD=${CHUANGLAN_PASSWORD}
      - CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
      - LOG_LEVEL=INFO
    ports:
      - "8000:8000"
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

创建 `.env` 文件：

```bash
CHUANGLAN_ACCOUNT=your_account
CHUANGLAN_PASSWORD=your_password
```

启动服务：

```bash
docker compose up -d
```

## 方式二：多租户模式部署

多租户模式无需配置账号密码：

```bash
docker run -d \
  --name chuanglan-mcp \
  -e CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send \
  -e LOG_LEVEL=INFO \
  -p 8000:8000 \
  ghcr.io/chuanglan/chuanglan-mcp:latest
```

## 构建自定义镜像

### Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制源代码
COPY src/ ./src/
COPY pyproject.toml .

# 设置环境变量
ENV PYTHONPATH=/app/src
ENV LOG_LEVEL=INFO

EXPOSE 8000

CMD ["python", "-m", "chuanglan_mcp"]
```

### 构建命令

```bash
docker build -t chuanglan-mcp:latest .
```

## 安全建议

### 1. 使用 Docker Secrets

```yaml
version: '3.8'

services:
  chuanglan-mcp:
    image: ghcr.io/chuanglan/chuanglan-mcp:latest
    environment:
      - CHUANGLAN_ACCOUNT_FILE=/run/secrets/chuanglan_account
      - CHUANGLAN_PASSWORD_FILE=/run/secrets/chuanglan_password
    secrets:
      - chuanglan_account
      - chuanglan_password

secrets:
  chuanglan_account:
    file: ./secrets/account.txt
  chuanglan_password:
    file: ./secrets/password.txt
```

### 2. 使用密钥管理服务

```bash
docker run -d \
  --name chuanglan-mcp \
  -e CHUANGLAN_ACCOUNT=$(aws secretsmanager get-secret-value --secret-id chuanglan/account --query SecretString --output text) \
  -e CHUANGLAN_PASSWORD=$(aws secretsmanager get-secret-value --secret-id chuanglan/password --query SecretString --output text) \
  ghcr.io/chuanglan/chuanglan-mcp:latest
```

## 故障排查

### 查看日志

```bash
docker logs chuanglan-mcp
```

### 进入容器

```bash
docker exec -it chuanglan-mcp bash
```

### 健康检查

```bash
curl http://localhost:8000/health
```

## 更新容器

```bash
# 拉取最新镜像
docker pull ghcr.io/chuanglan/chuanglan-mcp:latest

# 停止并删除旧容器
docker stop chuanglan-mcp && docker rm chuanglan-mcp

# 启动新容器
docker run -d \
  --name chuanglan-mcp \
  -e CHUANGLAN_ACCOUNT=your_account \
  -e CHUANGLAN_PASSWORD=your_password \
  ghcr.io/chuanglan/chuanglan-mcp:latest
```
