# VoiceChat 开发者指南

本指南面向希望深入了解 VoiceChat 项目架构和实现的开发者。

## 目录

- [架构概述](#架构概述)
- [后端架构](#后端架构)
- [前端架构](#前端架构)
- [数据流](#数据流)
- [实时通信](#实时通信)
- [音频处理](#音频处理)
- [安全机制](#安全机制)
- [性能优化](#性能优化)
- [调试技巧](#调试技巧)

## 架构概述

VoiceChat 采用前后端分离的架构：

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│   Flutter   │◄────────►│  FastAPI    │◄────────►│  Database   │
│   Client    │  HTTP/WS │   Server    │  SQL     │   (SQLite)  │
└─────────────┘         └─────────────┘         └─────────────┘
                               │
                               ▼
                        ┌─────────────┐
                        │   Whisper   │
                        │   Edge TTS  │
                        └─────────────┘
```

## 后端架构

### 项目结构

```
voice_chat_py/
├── app/
│   ├── api/              # API 路由层
│   │   ├── auth.py       # 认证端点
│   │   ├── users.py      # 用户端点
│   │   ├── rooms.py      # 房间端点
│   │   ├── messages.py   # 消息端点
│   │   ├── speech.py     # 语音端点
│   │   └── files.py      # 文件端点
│   ├── models.py         # 数据库模型
│   ├── schemas.py        # Pydantic 模式
│   ├── auth.py           # 认证逻辑
│   ├── websocket.py      # WebSocket 管理
│   ├── speech.py         # 语音处理
│   ├── utils.py          # 工具函数
│   ├── config.py         # 配置管理
│   └── database.py       # 数据库连接
├── main.py               # FastAPI 应用
└── run.py                # 启动脚本
```

### 核心组件

#### 1. 数据库模型 (models.py)

```python
class User(Base):
    # 用户信息
    id, username, email, hashed_password
    # 关系
    sent_messages, received_messages, rooms

class Room(Base):
    # 聊天室
    id, name, description, is_private, owner_id
    # 关系
    owner, members, messages

class Message(Base):
    # 消息
    id, sender_id, receiver_id, room_id
    content, voice_url, message_type, is_read
    # 关系
    sender, receiver, room
```

#### 2. API 路由 (api/)

每个路由文件遵循相同的模式：

```python
router = APIRouter(prefix="/endpoint", tags=["name"])

@router.post("/")
async def create_item(
    item: ItemCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # 业务逻辑
    pass
```

#### 3. WebSocket 管理 (websocket.py)

```python
class ConnectionManager:
    # 管理活跃连接
    active_connections: Dict[int, WebSocket]
    # 管理房间成员
    room_members: Dict[int, Set[int]]
    
    # 方法
    connect(), disconnect(), join_room(), leave_room()
    send_to_user(), broadcast_to_room()
```

#### 4. 语音处理 (speech.py)

```python
# 语音转文字 (Whisper)
async def speech_to_text(audio_file_path: str) -> str:
    model = get_whisper_model()
    result = model.transcribe(audio_file_path)
    return result["text"]

# 文字转语音 (Edge TTS)
async def text_to_speech(text: str, voice: str) -> str:
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(file_path)
    return file_path
```

### 请求流程

```
Client Request
    ↓
API Router
    ↓
Dependency Injection (Auth, DB)
    ↓
Business Logic
    ↓
Database Operations
    ↓
Response
    ↓
Client
```

## 前端架构

### 项目结构

```
voice_chat/lib/
├── main.dart              # 应用入口
├── models/                # 数据模型
│   ├── user.dart
│   ├── room.dart
│   ├── message.dart
│   └── websocket_message.dart
├── services/              # 服务层
│   ├── auth_service.dart
│   ├── room_service.dart
│   ├── message_service.dart
│   ├── speech_service.dart
│   ├── websocket_service.dart
│   └── audio_service.dart
├── providers/             # 状态管理
│   ├── auth_provider.dart
│   ├── room_provider.dart
│   └── message_provider.dart
├── screens/               # UI 屏幕
│   ├── login_screen.dart
│   ├── register_screen.dart
│   ├── home_screen.dart
│   ├── rooms_screen.dart
│   ├── chat_screen.dart
│   └── profile_screen.dart
├── widgets/               # 可复用组件
│   ├── custom_text_field.dart
│   ├── message_bubble.dart
│   └── voice_recorder.dart
└── utils/                 # 工具类
    ├── constants.dart
    ├── api_client.dart
    └── logger.dart
```

### 核心组件

#### 1. 数据模型 (models/)

使用 `json_serializable` 自动生成序列化代码：

```dart
@JsonSerializable()
class User {
  final int id;
  final String username;
  final String email;
  // ...
  
  factory User.fromJson(Map<String, dynamic> json) => 
      _$UserFromJson(json);
  Map<String, dynamic> toJson() => _$UserToJson(this);
}
```

#### 2. 服务层 (services/)

每个服务封装特定的业务逻辑：

```dart
class AuthService {
  final ApiClient _apiClient = ApiClient();
  
  Future<User> register({...}) async {
    final response = await _apiClient.post(...);
    return User.fromJson(jsonDecode(response.body));
  }
}
```

#### 3. 状态管理 (providers/)

使用 Provider 模式：

```dart
class AuthProvider with ChangeNotifier {
  User? _currentUser;
  bool _isLoading = false;
  
  Future<bool> login({...}) async {
    _isLoading = true;
    notifyListeners();
    
    try {
      _currentUser = await _authService.login(...);
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }
}
```

#### 4. WebSocket 服务 (websocket_service.dart)

```dart
class WebSocketService {
  WebSocketChannel? _channel;
  StreamController<WebSocketMessage> _messageController;
  
  Future<void> connect() async {
    _channel = WebSocketChannel.connect(Uri.parse(wsUrl));
    _channel!.stream.listen((data) {
      final message = WebSocketMessage.fromJson(jsonDecode(data));
      _messageController.add(message);
    });
  }
  
  void sendMessage(WebSocketMessage message) {
    _channel!.sink.add(jsonEncode(message.toJson()));
  }
}
```

### Widget 树结构

```
VoiceChatApp (MultiProvider)
└── MaterialApp
    └── AuthWrapper (Consumer<AuthProvider>)
        ├── LoginScreen
        └── HomeScreen (BottomNavigationBar)
            ├── RoomsScreen
            ├── ContactsScreen
            └── SettingsScreen
```

## 数据流

### 认证流程

```
1. 用户输入凭据
   ↓
2. AuthProvider.login()
   ↓
3. AuthService.login()
   ↓
4. API POST /api/auth/login
   ↓
5. 后端验证凭据
   ↓
6. 返回 JWT token
   ↓
7. 存储 token
   ↓
8. 获取当前用户
   ↓
9. 更新 UI
```

### 消息发送流程

```
1. 用户输入消息
   ↓
2. MessageProvider.sendTextMessage()
   ↓
3. MessageService.sendTextMessage()
   ↓
4. API POST /api/messages
   ↓
5. 后端保存消息
   ↓
6. 返回消息对象
   ↓
7. 更新本地状态
   ↓
8. UI 更新
   ↓
9. WebSocket 广播给其他用户
```

### 语音消息流程

```
1. 用户开始录音
   ↓
2. AudioService.startRecording()
   ↓
3. 用户结束录音
   ↓
4. AudioService.stopRecording()
   ↓
5. 返回音频文件路径
   ↓
6. MessageProvider.sendVoiceMessage()
   ↓
7. MessageService.sendVoiceMessage()
   ↓
8. API POST /api/messages (multipart)
   ↓
9. 后端保存音频文件
   ↓
10. 返回消息对象
    ↓
11. 更新本地状态
    ↓
12. UI 更新
```

## 实时通信

### WebSocket 连接管理

```dart
// 连接
await webSocketService.connect();

// 监听消息
webSocketService.messageStream.listen((message) {
  // 处理不同类型的消息
  switch (message.type) {
    case 'chat_message':
      // 添加到消息列表
      break;
    case 'user_joined':
      // 显示用户加入通知
      break;
    // ...
  }
});

// 发送消息
webSocketService.sendChatMessage(
  content: "Hello",
  roomId: 1,
  userId: 1,
  username: "user",
);
```

### 消息类型

| 类型 | 方向 | 描述 |
|------|------|------|
| join_room | Client → Server | 加入房间 |
| leave_room | Client → Server | 离开房间 |
| chat_message | Client → Server | 发送聊天消息 |
| voice_call | Client → Server | 语音通话信号 |
| typing | Client → Server | 正在输入 |
| user_joined | Server → Client | 用户加入通知 |
| user_left | Server → Client | 用户离开通知 |

## 音频处理

### 录音流程

```dart
// 1. 请求权限
final hasPermission = await audioService.hasPermission();

// 2. 开始录音
await audioService.startRecording();

// 3. 停止录音
final filePath = await audioService.stopRecording();

// 4. 上传文件
await messageService.sendVoiceMessage(
  voiceFilePath: filePath,
  roomId: roomId,
);
```

### 播放流程

```dart
// 1. 播放
await audioService.playAudio(voiceUrl);

// 2. 暂停
await audioService.pauseAudio();

// 3. 停止
await audioService.stopAudio();
```

### 语音转文字

```dart
// 1. 录音
final filePath = await audioService.stopRecording();

// 2. 发送到后端
final text = await speechService.speechToText(filePath);

// 3. 显示文本
showMessage(text);
```

## 安全机制

### 后端安全

1. **JWT 认证**
```python
# 生成 token
access_token = create_access_token(
    data={"sub": user.username},
    expires_delta=timedelta(minutes=30)
)

# 验证 token
async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    user = get_user_by_username(payload["sub"])
    return user
```

2. **密码哈希**
```python
hashed_password = get_password_hash(password)
# 使用 bcrypt
```

3. **依赖注入**
```python
@router.post("/messages")
async def create_message(
    message: MessageCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # current_user 已经过验证
    pass
```

### 前端安全

1. **Token 存储**
```dart
// 使用 shared_preferences
await prefs.setString('auth_token', token);
```

2. **请求拦截**
```dart
Map<String, String> get _headers => {
  'Content-Type': 'application/json',
  if (_token != null) 'Authorization': 'Bearer $_token',
};
```

3. **权限请求**
```dart
final status = await Permission.microphone.request();
if (!status.isGranted) {
  // 处理拒绝
}
```

## 性能优化

### 后端优化

1. **数据库连接池**
```python
engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=10
)
```

2. **异步操作**
```python
@router.get("/")
async def get_items():
    items = await db.execute(select(Item))
    return items
```

3. **缓存**
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_cached_data(key: str):
    return expensive_operation(key)
```

### 前端优化

1. **懒加载**
```dart
ListView.builder(
  itemBuilder: (context, index) {
    return MessageBubble(message: messages[index]);
  },
)
```

2. **状态管理**
```dart
// 只更新需要更新的部分
setState(() {
  _messages.insert(0, newMessage);
});
```

3. **图片优化**
```dart
// 使用缓存
CachedNetworkImage(imageUrl: avatarUrl)
```

## 调试技巧

### 后端调试

1. **启用调试日志**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

2. **使用 Swagger UI**
访问 `http://localhost:8000/docs`

3. **查看请求日志**
```python
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    return response
```

### 前端调试

1. **使用 Flutter DevTools**
```bash
flutter pub global activate devtools
flutter pub global run devtools
```

2. **打印日志**
```dart
Logger.debug('Debug message');
Logger.error('Error message', error);
```

3. **热重载**
- 按 `r` - 热重载
- 按 `R` - 热重启
- 按 `p` - 显示网格
- 按 `o` - 切换平台
- 按 `q` - 退出

4. **性能分析**
```bash
flutter run --profile
```

## 测试

### 后端测试

```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register_user():
    response = client.post(
        "/api/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpass"
        }
    )
    assert response.status_code == 201
    assert response.json()["username"] == "testuser"
```

### 前端测试

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:voice_chat/main.dart';

void main() {
  testWidgets('Login screen renders', (WidgetTester tester) async {
    await tester.pumpWidget(MyApp());
    expect(find.text('Login'), findsOneWidget);
  });
}
```

---

**继续探索和改进 VoiceChat！** 🚀