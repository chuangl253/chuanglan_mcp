# 数据模型

本文档说明项目使用的数据模型。

## 请求模型

### SmsSendRequest

短信发送请求模型。

```python
class SmsSendRequest(BaseModel):
    phone_numbers: str          # 手机号，逗号分隔，最多 1000 个
    template_id: str            # 模板 ID
    template_param_json: Optional[List[Dict[str, str]]]  # 模板参数
    signature: Optional[str]    # 短信签名
    report: str                 # 状态回执开关，"true" 或 "false"
    callback_url: Optional[str] # 回调地址
    uid: Optional[str]          # 自定义参数
    extend: Optional[str]       # 扩展码
```

### BalanceRequest

余额查询请求模型。

```python
class BalanceRequest(BaseModel):
    account: str    # API 账号
    password: str   # API 密码
```

### StatusRequest

状态查询请求模型。

```python
class StatusRequest(BaseModel):
    account: str        # API 账号
    password: str       # API 密码
    task_id: str        # 任务 ID
    start_time: Optional[str]  # 开始时间
    end_time: Optional[str]    # 结束时间
    page: int           # 页码
    page_size: int      # 每页数量
```

## 响应模型

### SmsResponse

短信发送响应模型。

```python
class SmsResponse(BaseModel):
    code: str           # 返回码，"000000" 表示成功
    msg: str            # 返回消息
    msg_id: Optional[str]       # 消息 ID
    time: Optional[str]         # 响应时间
    success_num: int    # 成功数量
    fail_num: int       # 失败数量
    error_msg: str      # 错误描述
    success: bool       # 是否成功（根据 code 自动设置）
```

### BalanceResponse

余额查询响应模型。

```python
class BalanceResponse(BaseModel):
    code: str           # 返回码，"0" 表示成功
    msg: str            # 返回消息
    balance: Optional[float]    # 余额
    success: bool       # 是否成功（根据 code 自动设置）
```

### StatusResponse

状态查询响应模型。

```python
class StatusResponse(BaseModel):
    code: str                   # 返回码，"0" 表示成功
    msg: str                    # 返回消息
    statuses: List[StatusItem]  # 状态列表
    total: int                  # 总数
    page: int                   # 页码
    page_size: int              # 每页数量
    success: bool               # 是否成功（根据 code 自动设置）
```

### StatusItem

单条短信状态。

```python
class StatusItem(BaseModel):
    phone: str              # 手机号
    status: str             # 发送状态（如 "DELIVRD"）
    send_time: Optional[str]    # 发送时间
    receive_time: Optional[str] # 接收时间
    report_status: Optional[str] # 报告状态
```

### APIResponse

通用 API 响应模型。

```python
class APIResponse(BaseModel):
    success: bool               # 是否成功
    data: Optional[dict]        # 响应数据
    error: Optional[str]        # 错误信息
    code: Optional[str]         # 错误码
```

## 模型验证

所有模型都使用 Pydantic v2 进行验证：

### 手机号验证

```python
# 必须是 11 位数字
SmsSendRequest(phone_numbers="13800138000", ...)  # ✓
SmsSendRequest(phone_numbers="1380013800a", ...)  # ✗
SmsSendRequest(phone_numbers="1380013800", ...)   # ✗ (不足 11 位)

# 支持逗号分隔多个手机号
SmsSendRequest(phone_numbers="13800138000,13900139000", ...)  # ✓
```

### 时间格式验证

```python
# 必须是 yyyy-MM-dd HH:mm:ss 格式
StatusRequest(start_time="2024-01-01 12:00:00", ...)  # ✓
StatusRequest(start_time="2024/01/01 12:00:00", ...)  # ✗
```

### report 参数验证

```python
# 必须是 "true" 或 "false"
SmsSendRequest(report="true", ...)   # ✓
SmsSendRequest(report="false", ...)  # ✓
SmsSendRequest(report="True", ...)   # ✗
```

### 自动类型转换

```python
# Pydantic 会自动进行类型转换
response = BalanceResponse(code="0", msg="成功", balance="100.5")
# balance 会自动转换为 float: 100.5
```

### 自动设置 success 字段

```python
# SmsResponse 根据 code=="000000" 自动设置 success
SmsResponse(code="000000", ...)  # success=True
SmsResponse(code="102", ...)     # success=False

# BalanceResponse 和 StatusResponse 根据 code=="0" 自动设置 success
BalanceResponse(code="0", ...)   # success=True
BalanceResponse(code="102", ...) # success=False
```

## 序列化

所有模型都支持序列化为字典：

```python
response = SmsResponse(code="000000", success=True, ...)
data = response.model_dump()
# {'code': '000000', 'success': True, ...}

# 序列化为 JSON
json_str = response.model_dump_json()
```
