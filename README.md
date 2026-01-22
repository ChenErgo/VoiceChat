# VoiceChat

一个功能完整的实时语音聊天应用，支持语音消息、实时通话、语音转文字和文字转语音功能。

## 项目概述

VoiceChat 是一个现代化的语音聊天应用，采用前后端分离架构：

- **后端**: Python (FastAPI) - 提供 REST API 和 WebSocket 实时通信
- **前端**: Flutter - 跨平台移动应用（支持 Android 和 iOS）

## 主要功能

### 用户功能
- ✅ 用户注册和登录
- ✅ JWT 身份验证
- ✅ 用户资料管理

### 聊天功能
- ✅ 房间聊天
- ✅ 私聊（直接消息）
- ✅ 实时消息推送（WebSocket）
- ✅ 消息历史记录

### 语音功能
- ✅ 语音消息录制
- ✅ 语音消息播放
- ✅ 实时语音通话（基础框架）
- ✅ 语音转文字（使用 OpenAI Whisper）
- ✅ 文字转语音（使用 Edge TTS）

### 界面特性
- ✅ Material Design 3 设计
- ✅ 深色模式支持
- ✅ 响应式布局
- ✅ 流畅的动画效果

## 技术栈

### 后端 (voice_chat_py)
- **框架**: FastAPI
- **数据库**: SQLite + SQLAlchemy ORM
- **认证**: JWT (python-jose)
- **实时通信**: WebSocket
- **语音处理**: 
  - OpenAI Whisper (语音转文字)
  - Edge TTS (文字转语音)
- **音频处理**: pydub
- **其他**: passlib, python-multipart

### 前端 (voice_chat)
- **框架**: Flutter 3.10+
- **语言**: Dart 3.0+
- **状态管理**: Provider
- **网络**: HTTP + WebSocket
- **音频**: record, audioplayers, flutter_sound
- **权限**: permission_handler
- **本地存储**: shared_preferences

## 快速开始

### 前置要求

- Python 3.8+
- Flutter SDK 3.10+
- Android Studio / Xcode（用于移动开发）

### 1. 启动后端服务

```bash
cd voice_chat_py

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，设置你的配置

# 启动服务器
python run.py
```

后端服务将运行在 `http://localhost:8000`

API 文档: `http://localhost:8000/docs`

### 2. 启动 Flutter 应用

```bash
cd voice_chat

# 安装依赖
flutter pub get

# 生成 JSON 序列化代码
flutter pub run build_runner build --delete-conflicting-outputs

# 配置 API 地址（如果需要）
# 编辑 lib/utils/constants.dart，更新 baseUrl 和 wsUrl

# 运行应用
flutter run
```

## 项目结构

```
VoiceChat/
├── voice_chat/              # Flutter 移动应用
│   ├── lib/
│   │   ├── main.dart
│   │   ├── models/          # 数据模型
│   │   ├── services/        # 服务层
│   │   ├── providers/       # 状态管理
│   │   ├── screens/         # UI 界面
│   │   ├── widgets/         # 可复用组件
│   │   └── utils/           # 工具类
│   ├── android/             # Android 配置
│   ├── ios/                 # iOS 配置
│   └── pubspec.yaml
│
└── voice_chat_py/           # Python 后端服务
    ├── app/
    │   ├── api/             # API 路由
    │   ├── models.py        # 数据库模型
    │   ├── schemas.py       # Pydantic 模式
    │   ├── auth.py          # 认证工具
    │   ├── websocket.py     # WebSocket 管理
    │   └── ...
    ├── main.py              # FastAPI 应用
    ├── requirements.txt     # Python 依赖
    └── .env.example         # 环境变量模板
```

## API 端点

### 认证
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

### 房间
- `GET /api/rooms` - 获取房间列表
- `POST /api/rooms` - 创建房间
- `POST /api/rooms/{id}/join` - 加入房间
- `POST /api/rooms/{id}/leave` - 离开房间

### 消息
- `POST /api/messages` - 发送消息（文本或语音）
- `GET /api/messages/room/{id}` - 获取房间消息
- `GET /api/messages/direct/{id}` - 获取私聊消息

### 语音
- `POST /api/speech/speech-to-text` - 语音转文字
- `POST /api/speech/text-to-speech` - 文字转语音

### WebSocket
- `WS /ws?token={token}` - 实时通信连接

## 功能演示

### 1. 用户注册和登录
- 填写用户名、邮箱和密码注册新账户
- 使用用户名和密码登录
- JWT token 自动存储

### 2. 创建和加入聊天室
- 点击浮动按钮创建新聊天室
- 从房间列表选择房间加入
- 查看房间成员列表

### 3. 发送文本消息
- 在聊天界面输入文本
- 点击发送按钮发送消息
- 消息实时推送给所有在线用户

### 4. 发送语音消息
- 按住麦克风按钮开始录音
- 松开按钮结束录音并发送
- 点击语音消息播放音频

### 5. 语音转文字
- 上传音频文件
- 自动转换为文字显示

### 6. 文字转语音
- 输入文字内容
- 生成语音文件并播放

## 配置说明

### 后端配置 (.env)

```env
# 数据库
DATABASE_URL=sqlite:///./voice_chat.db

# JWT 密钥
SECRET_KEY=your-secret-key-here

# 服务器配置
HOST=0.0.0.0
PORT=8000

# 上传目录
UPLOAD_DIR=./uploads

# OpenAI API（可选，用于增强语音功能）
OPENAI_API_KEY=your-openai-api-key-here
```

### 前端配置 (lib/utils/constants.dart)

```dart
class AppConstants {
  // 后端 API 地址
  static const String baseUrl = 'http://localhost:8000';
  static const String wsUrl = 'ws://localhost:8000/ws';
  
  // ... 其他配置
}
```

## 开发指南

### 后端开发

```bash
cd voice_chat_py

# 激活虚拟环境
source venv/bin/activate

# 运行开发服务器（自动重载）
python run.py

# 运行测试
pytest

# 数据库迁移
alembic revision --autogenerate -m "描述"
alembic upgrade head
```

### 前端开发

```bash
cd voice_chat

# 热重载开发
flutter run

# 查看可用设备
flutter devices

# 在特定设备上运行
flutter run -d <device_id>

# 构建生产版本
flutter build apk --release
flutter build ios --release
```

## 故障排除

### 后端问题

**端口被占用**
- 修改 `.env` 文件中的 `PORT` 配置

**数据库错误**
- 删除 `voice_chat.db` 文件，重启服务器自动重建

**Whisper 模型下载失败**
- 检查网络连接
- 首次使用会自动下载模型，需要几分钟

### 前端问题

**依赖安装失败**
```bash
flutter clean
flutter pub get
```

**JSON 序列化错误**
```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

**WebSocket 连接失败**
- 确保后端服务正在运行
- 检查 API URL 配置
- 验证网络连接

**权限被拒绝**
- Android: 检查 `AndroidManifest.xml` 权限配置
- iOS: 检查 `Info.plist` 权限描述
- 确保在运行时授予权限

## 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue。

## 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的 Python Web 框架
- [Flutter](https://flutter.dev/) - Google 的 UI 工具包
- [OpenAI Whisper](https://github.com/openai/whisper) - 语音识别模型
- [Edge TTS](https://github.com/rany2/edge-tts) - 微软 Edge 文字转语音

---

**注意**: 本项目仅供学习和演示使用。在生产环境中使用前，请确保：
- 使用强密码和安全的 JWT 密钥
- 配置 HTTPS/TLS 加密
- 实现速率限制和输入验证
- 定期更新依赖包
- 备份数据库

## 项目截图

![IMG_6140](images/IMG_6140.PNG)

![IMG_6141](images/IMG_6141.PNG)

![IMG_6142](images/IMG_6142.PNG)

![IMG_6143](images/IMG_6143.PNG)

![IMG_6144](images/IMG_6144.PNG)

![IMG_6145](images/IMG_6145.PNG)