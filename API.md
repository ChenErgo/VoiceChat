# VoiceChat API 文档

VoiceChat 后端 API 的完整参考文档。

## 基础信息

- **Base URL**: `http://localhost:8000`
- **API 版本**: v1.0.0
- **认证方式**: JWT Bearer Token
- **响应格式**: JSON

## 认证

### 注册用户

创建新用户账户。

**端点**: `POST /api/auth/register`

**请求体**:
```json
{
  "username": "string (required, 3-50 chars)",
  "email": "string (required, valid email)",
  "password": "string (required, min 6 chars)",
  "full_name": "string (optional)"
}
```

**响应** (201 Created):
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "avatar_url": null,
  "is_active": true,
  "created_at": "2026-01-21T00:00:00Z"
}
```

**错误响应**:
- 400: 用户名或邮箱已存在
- 422: 验证错误

---

### 用户登录

使用用户名和密码登录。

**端点**: `POST /api/auth/login`

**请求体** (form-data):
```
username: string
password: string
```

**响应** (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**错误响应**:
- 401: 用户名或密码错误

---

### 获取当前用户

获取当前登录用户的信息。

**端点**: `GET /api/auth/me`

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "avatar_url": null,
  "is_active": true,
  "created_at": "2026-01-21T00:00:00Z"
}
```

**错误响应**:
- 401: 未授权

---

## 用户

### 获取用户列表

获取所有用户的列表。

**端点**: `GET /api/users`

**查询参数**:
- `skip` (integer, optional): 跳过的记录数，默认 0
- `limit` (integer, optional): 返回的记录数，默认 100

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe",
    "avatar_url": null,
    "is_active": true,
    "created_at": "2026-01-21T00:00:00Z"
  }
]
```

---

### 获取用户详情

根据 ID 获取特定用户的信息。

**端点**: `GET /api/users/{user_id}`

**路径参数**:
- `user_id` (integer, required): 用户 ID

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "avatar_url": null,
  "is_active": true,
  "created_at": "2026-01-21T00:00:00Z"
}
```

**错误响应**:
- 404: 用户不存在

---

## 房间

### 获取房间列表

获取所有聊天室的列表。

**端点**: `GET /api/rooms`

**查询参数**:
- `skip` (integer, optional): 跳过的记录数，默认 0
- `limit` (integer, optional): 返回的记录数，默认 100

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "name": "General Chat",
    "description": "General discussion room",
    "is_private": false,
    "owner_id": 1,
    "created_at": "2026-01-21T00:00:00Z",
    "member_count": 5
  }
]
```

---

### 创建房间

创建新的聊天室。

**端点**: `POST /api/rooms`

**请求体**:
```json
{
  "name": "string (required)",
  "description": "string (optional)",
  "is_private": "boolean (optional, default: false)"
}
```

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (201 Created):
```json
{
  "id": 1,
  "name": "General Chat",
  "description": "General discussion room",
  "is_private": false,
  "owner_id": 1,
  "created_at": "2026-01-21T00:00:00Z",
  "member_count": 1
}
```

**错误响应**:
- 422: 验证错误

---

### 获取房间详情

获取特定房间的详细信息。

**端点**: `GET /api/rooms/{room_id}`

**路径参数**:
- `room_id` (integer, required): 房间 ID

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "id": 1,
  "name": "General Chat",
  "description": "General discussion room",
  "is_private": false,
  "owner_id": 1,
  "created_at": "2026-01-21T00:00:00Z",
  "member_count": 5
}
```

**错误响应**:
- 404: 房间不存在

---

### 加入房间

加入指定的聊天室。

**端点**: `POST /api/rooms/{room_id}/join`

**路径参数**:
- `room_id` (integer, required): 房间 ID

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "id": 1,
  "user_id": 1,
  "room_id": 1,
  "joined_at": "2026-01-21T00:00:00Z",
  "username": "john_doe"
}
```

**错误响应**:
- 400: 已是房间成员
- 404: 房间不存在

---

### 离开房间

离开指定的聊天室。

**端点**: `POST /api/rooms/{room_id}/leave`

**路径参数**:
- `room_id` (integer, required): 房间 ID

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "message": "Left room successfully"
}
```

**错误响应**:
- 404: 不是房间成员

---

### 获取房间成员

获取指定房间的所有成员。

**端点**: `GET /api/rooms/{room_id}/members`

**路径参数**:
- `room_id` (integer, required): 房间 ID

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "user_id": 1,
    "room_id": 1,
    "joined_at": "2026-01-21T00:00:00Z",
    "username": "john_doe"
  }
]
```

---

## 消息

### 发送消息

发送文本或语音消息。

**端点**: `POST /api/messages`

**请求体** (form-data):
```
content: string (optional, for text messages)
message_type: string (required, "text" or "voice")
receiver_id: integer (optional, for direct messages)
room_id: integer (optional, for room messages)
voice_file: file (required for voice messages)
```

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (201 Created):
```json
{
  "id": 1,
  "sender_id": 1,
  "sender_username": "john_doe",
  "receiver_id": null,
  "room_id": 1,
  "content": "Hello, world!",
  "voice_url": null,
  "message_type": "text",
  "is_read": false,
  "created_at": "2026-01-21T00:00:00Z"
}
```

**错误响应**:
- 400: 验证错误
- 422: 缺少必填字段

---

### 获取私聊消息

获取与特定用户的私聊消息。

**端点**: `GET /api/messages/direct/{user_id}`

**路径参数**:
- `user_id` (integer, required): 用户 ID

**查询参数**:
- `skip` (integer, optional): 跳过的记录数，默认 0
- `limit` (integer, optional): 返回的记录数，默认 100

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "sender_id": 1,
    "sender_username": "john_doe",
    "receiver_id": 2,
    "room_id": null,
    "content": "Hello!",
    "voice_url": null,
    "message_type": "text",
    "is_read": false,
    "created_at": "2026-01-21T00:00:00Z"
  }
]
```

---

### 获取房间消息

获取指定房间的消息。

**端点**: `GET /api/messages/room/{room_id}`

**路径参数**:
- `room_id` (integer, required): 房间 ID

**查询参数**:
- `skip` (integer, optional): 跳过的记录数，默认 0
- `limit` (integer, optional): 返回的记录数，默认 100

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "sender_id": 1,
    "sender_username": "john_doe",
    "receiver_id": null,
    "room_id": 1,
    "content": "Hello, everyone!",
    "voice_url": null,
    "message_type": "text",
    "is_read": false,
    "created_at": "2026-01-21T00:00:00Z"
  }
]
```

---

## 语音

### 语音转文字

将语音音频转换为文字。

**端点**: `POST /api/speech/speech-to-text`

**请求体** (form-data):
```
audio_file: file (required)
```

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "text": "Hello, this is a test message."
}
```

**错误响应**:
- 400: 无效的音频文件
- 500: 语音识别失败

---

### 文字转语音

将文字转换为语音。

**端点**: `POST /api/speech/text-to-speech`

**请求体**:
```json
{
  "text": "string (required)",
  "voice": "string (optional, default: en-US-AriaNeural)"
}
```

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应** (200 OK):
```json
{
  "audio_url": "/api/files/tts/audio_file.mp3"
}
```

**错误响应**:
- 400: 无效的文本
- 500: 语音生成失败

---

## 文件

### 获取文件

下载上传的文件。

**端点**: `GET /api/files/{file_path}`

**路径参数**:
- `file_path` (string, required): 文件路径

**请求头**:
```
Authorization: Bearer {access_token}
```

**响应**: 文件内容

**错误响应**:
- 404: 文件不存在

---

## WebSocket

### 连接

建立 WebSocket 连接进行实时通信。

**端点**: `WS /ws`

**查询参数**:
- `token` (string, required): JWT access token

**连接示例**:
```javascript
const ws = new WebSocket('ws://localhost:8000/ws?token=your_token');

ws.onmessage = (event) => {
  const message = JSON.parse(event.data);
  console.log(message);
};
```

### 消息类型

#### 加入房间

**客户端 → 服务器**:
```json
{
  "type": "join_room",
  "room_id": 1,
  "sender_id": 1,
  "sender_username": "john_doe"
}
```

#### 离开房间

**客户端 → 服务器**:
```json
{
  "type": "leave_room",
  "room_id": 1,
  "sender_id": 1,
  "sender_username": "john_doe"
}
```

#### 发送聊天消息

**客户端 → 服务器**:
```json
{
  "type": "chat_message",
  "content": "Hello, everyone!",
  "room_id": 1,
  "sender_id": 1,
  "sender_username": "john_doe"
}
```

#### 语音通话

**客户端 → 服务器**:
```json
{
  "type": "voice_call",
  "room_id": 1,
  "sender_id": 1,
  "sender_username": "john_doe",
  "data": {
    "signal": "offer/answer/candidate",
    "sdp": "...",
    "candidate": "..."
  }
}
```

#### 正在输入

**客户端 → 服务器**:
```json
{
  "type": "typing",
  "room_id": 1,
  "sender_id": 1,
  "sender_username": "john_doe",
  "data": {
    "is_typing": true
  }
}
```

#### 用户加入通知

**服务器 → 客户端**:
```json
{
  "type": "user_joined",
  "user_id": 2,
  "username": "jane_doe",
  "room_id": 1
}
```

#### 用户离开通知

**服务器 → 客户端**:
```json
{
  "type": "user_left",
  "user_id": 2,
  "username": "jane_doe",
  "room_id": 1
}
```

---

## 健康检查

### 健康状态

检查服务器健康状态。

**端点**: `GET /health`

**响应** (200 OK):
```json
{
  "status": "healthy",
  "active_connections": 10,
  "active_rooms": 3
}
```

---

## 错误响应

所有错误响应遵循以下格式：

```json
{
  "detail": "Error message description"
}
```

### 常见 HTTP 状态码

- **200 OK**: 请求成功
- **201 Created**: 资源创建成功
- **400 Bad Request**: 请求参数错误
- **401 Unauthorized**: 未授权
- **403 Forbidden**: 禁止访问
- **404 Not Found**: 资源不存在
- **422 Unprocessable Entity**: 验证错误
- **500 Internal Server Error**: 服务器内部错误

---

## 速率限制

当前版本未实施速率限制。生产环境建议实施：

- 每分钟最多 100 次请求
- 每小时最多 1000 次请求

---

## 分页

列表端点支持分页：

```
GET /api/rooms?skip=0&limit=20
```

- `skip`: 跳过的记录数
- `limit`: 每页返回的记录数（最大 100）

---

## API 使用示例

### cURL 示例

```bash
# 注册
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
  }'

# 登录
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass123"

# 获取房间列表
curl -X GET http://localhost:8000/api/rooms \
  -H "Authorization: Bearer YOUR_TOKEN"

# 发送消息
curl -X POST http://localhost:8000/api/messages \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "content=Hello!" \
  -F "message_type=text" \
  -F "room_id=1"
```

---

## 交互式文档

启动服务器后，访问以下地址查看交互式 API 文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

**注意**: 
- 所有需要认证的端点都需要在请求头中包含有效的 JWT token
- token 默认有效期为 30 分钟
- 请妥善保管您的 access token