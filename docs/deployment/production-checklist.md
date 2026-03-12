# 生产环境部署检查清单

## 部署前检查

### 环境配置

- [ ] Python 3.10+ 已安装
- [ ] 依赖已安装 (`pip install -r requirements.txt`)
- [ ] 环境变量已配置
  - [ ] `CHUANGLAN_ACCOUNT` (单租户模式)
  - [ ] `CHUANGLAN_PASSWORD` (单租户模式)
  - [ ] `CHUANGLAN_SMS_URL`
  - [ ] `CHUANGLAN_BALANCE_URL`
  - [ ] `LOG_LEVEL`

### 安全配置

- [ ] `.env` 文件未提交到版本控制
- [ ] 使用环境变量或密钥管理服务存储凭证
- [ ] 启用了 HmacSHA256 签名鉴权（可选）
  - [ ] `CHUANGLAN_API_KEY` 已配置
  - [ ] `ENABLE_SIGNATURE=true`
- [ ] 配置了合理的超时和重试策略
  - [ ] `REQUEST_TIMEOUT=30`
  - [ ] `REQUEST_MAX_RETRIES=3`

### 网络配置

- [ ] 防火墙规则已配置
- [ ] 可以访问创蓝 API 端点
- [ ] IP 白名单已配置（如需要）

## 部署步骤

### 1. 代码部署

```bash
# 克隆代码
git clone <repository-url>
cd chuanglan-mcp

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
pip install -e .
```

### 2. 配置环境变量

```bash
# 生产环境
export CHUANGLAN_ACCOUNT=prod_account
export CHUANGLAN_PASSWORD=prod_password
export CHUANGLAN_SMS_URL=https://smssh.253.com/msg/sms/v2/tpl/send
export LOG_LEVEL=WARNING
export REQUEST_TIMEOUT=30
```

### 3. 启动服务

```bash
# 使用 fastmcp
fastmcp run chuanglan_mcp

# 或使用 systemd (Linux)
sudo systemctl start chuanglan-mcp
sudo systemctl enable chuanglan-mcp
```

## 验证测试

### 功能测试

- [ ] 查询余额测试
  ```bash
  python -c "from chuanglan_mcp import query_balance; import asyncio; print(asyncio.run(query_balance()))"
  ```

- [ ] 发送短信测试
  ```bash
  python -c "from chuanglan_mcp import send_template_sms; import asyncio; print(asyncio.run(send_template_sms('13800138000', '1020299641', [{'param1': 'test'}])))"
  ```

- [ ] 账号验证测试
  ```bash
  python -c "from chuanglan_mcp import configure_account; import asyncio; print(asyncio.run(configure_account()))"
  ```

### 性能测试

- [ ] 响应时间 < 3 秒
- [ ] 并发请求测试通过
- [ ] 内存使用正常

### 日志检查

- [ ] 日志级别设置正确
- [ ] 敏感信息已脱敏
- [ ] 错误日志可正常记录

## 监控配置

### 健康检查

配置健康检查端点：

```yaml
# Kubernetes 示例
livenessProbe:
  httpGet:
    path: /health
    port: 8000
  initialDelaySeconds: 30
  periodSeconds: 10
```

### 告警配置

- [ ] 服务宕机告警
- [ ] API 错误率告警
- [ ] 余额不足告警

### 指标收集

- [ ] 请求次数指标
- [ ] 响应时间指标
- [ ] 错误率指标

## 备份与恢复

### 配置备份

- [ ] 环境变量已备份
- [ ] 配置文件已备份

### 恢复流程

- [ ] 恢复步骤已文档化
- [ ] 恢复流程已测试

## 安全审计

### 访问控制

- [ ] 只有授权用户可以访问
- [ ] API 密钥已妥善保管

### 日志审计

- [ ] 所有工具调用已记录
- [ ] 日志保留策略已配置

### 凭证管理

- [ ] 定期轮换凭证
- [ ] 凭证泄露应急预案

## 应急预案

### 故障处理

- [ ] 故障分级已定义
- [ ] 应急联系人已确定
- [ ] 故障恢复流程已文档化

### 回滚方案

- [ ] 回滚步骤已文档化
- [ ] 回滚流程已测试

## 文档更新

- [ ] 部署文档已更新
- [ ] 运维手册已更新
- [ ] 故障排查指南已更新

## 部署完成

- [ ] 所有检查项通过
- [ ] 相关负责人已确认
- [ ] 监控告警已生效

---

## 快速检查命令

```bash
# 检查服务状态
systemctl status chuanglan-mcp

# 查看日志
journalctl -u chuanglan-mcp -f

# 测试 API
curl http://localhost:8000/health

# 检查 Python 进程
ps aux | grep chuanglan
```

## 联系支持

遇到问题？

- 技术支持：support@chuanglan.com
- 紧急联系：[填写紧急联系人]
