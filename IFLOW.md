# VoiceChat 项目

## 项目概述

VoiceChat 是一个功能完整的实时语音聊天应用，采用前后端分离架构：

- **后端**: Python (FastAPI) - 提供 REST API 和 WebSocket 实时通信
- **前端**: Flutter - 跨平台移动应用（支持 Android 和 iOS）

## 核心功能

- ✅ 用户认证系统（注册、登录、JWT）
- ✅ 房间聊天和私聊
- ✅ 实时消息推送（WebSocket）
- ✅ 语音消息录制和播放
- ✅ 语音转文字（OpenAI Whisper）
- ✅ 文字转语音（Edge TTS）
- ✅ Material Design 3 UI
- ✅ 深色模式支持

## 项目结构

```
VoiceChat/
├── voice_chat/              # Flutter 移动应用
│   ├── lib/
│   │   ├── main.dart
│   │   ├── models/          # 数据模型（User, Room, Message）
│   │   ├── services/        # 服务层（API 调用、WebSocket、音频处理）
│   │   ├── providers/       # 状态管理（Provider）
│   │   ├── screens/         # UI 界面（登录、注册、主页、聊天）
│   │   ├── widgets/         # 可复用组件
│   │   └── utils/           # 工具类（API 客户端、常量、日志）
│   ├── android/             # Android 配置和权限
│   ├── ios/                 # iOS 配置和权限
│   └── pubspec.yaml
│
└── voice_chat_py/           # Python 后端服务
    ├── app/
    │   ├── api/             # API 路由（auth, users, rooms, messages, speech）
    │   ├── models.py        # 数据库模型（User, Room, Message）
    │   ├── schemas.py       # Pydantic 模式
    │   ├── auth.py          # JWT 认证
    │   ├── websocket.py     # WebSocket 连接管理
    │   ├── speech.py        # 语音处理服务
    │   ├── utils.py         # 文件上传工具
    │   ├── config.py        # 配置管理
    │   └── database.py      # 数据库连接
    ├── main.py              # FastAPI 应用入口
    ├── run.py               # 服务器启动脚本
    ├── requirements.txt     # Python 依赖
    └── .env.example         # 环境变量模板
```

## 技术栈

### 后端
- FastAPI 0.109.0
- SQLAlchemy 2.0.25
- WebSocket (FastAPI 内置)
- OpenAI Whisper (语音转文字)
- Edge TTS (文字转语音)
- JWT 认证
- SQLite 数据库

### 前端
- Flutter 3.10+
- Dart 3.0+
- Provider (状态管理)
- HTTP + WebSocket (网络通信)
- record, audioplayers (音频处理)
- permission_handler (权限管理)

## 开发环境

### 系统环境
- **操作系统**: macOS (Darwin 25.3.0)
- **Git**: 2.51.1
- **curl**: 8.7.1
- **ffmpeg**: 已安装

### Python 环境
- **当前状态**: Python3 未找到（需要安装 Python 3.8+）

### Flutter 环境
- **项目已初始化**: ✅
- **依赖安装**: 🔄 进行中

## 快速开始

### 启动后端

```bash
cd voice_chat_py

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 配置环境
cp .env.example .env
# 编辑 .env 文件

# 启动服务器
python run.py

# 或使用启动脚本
chmod +x start.sh
./start.sh
```

后端服务: `http://localhost:8000`
API 文档: `http://localhost:8000/docs`

### 启动前端

```bash
cd voice_chat

# 安装依赖
flutter pub get

# 生成 JSON 序列化代码
flutter pub run build_runner build --delete-conflicting-outputs

# 运行应用
flutter run
```

## API 端点

### 认证
- `POST /api/auth/register` - 注册
- `POST /api/auth/login` - 登录
- `GET /api/auth/me` - 获取当前用户

### 房间
- `GET /api/rooms` - 获取房间列表
- `POST /api/rooms` - 创建房间
- `POST /api/rooms/{id}/join` - 加入房间
- `POST /api/rooms/{id}/leave` - 离开房间

### 消息
- `POST /api/messages` - 发送消息
- `GET /api/messages/room/{id}` - 获取房间消息
- `GET /api/messages/direct/{id}` - 获取私聊消息

### 语音
- `POST /api/speech/speech-to-text` - 语音转文字
- `POST /api/speech/text-to-speech` - 文字转语音

### WebSocket
- `WS /ws?token={token}` - 实时通信

## 配置文件

### 后端配置 (.env)
```env
DATABASE_URL=sqlite:///./voice_chat.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
HOST=0.0.0.0
PORT=8000
UPLOAD_DIR=./uploads
```

### 前端配置 (lib/utils/constants.dart)
```dart
static const String baseUrl = 'http://localhost:8000';
static const String wsUrl = 'ws://localhost:8000/ws';
```

## 开发约定

### 后端
- 遵循 FastAPI 最佳实践
- 使用 Pydantic 进行数据验证
- 异步 API 设计
- WebSocket 实时通信

### 前端
- 遵循 Flutter Material Design 3 指南
- 使用 Provider 进行状态管理
- 响应式布局设计
- 错误处理和用户反馈

## 当前状态

### 已完成
- ✅ Python 后端完整实现
- ✅ Flutter 项目结构
- ✅ 所有 UI 界面
- ✅ 音频录制和播放
- ✅ WebSocket 连接管理
- ✅ 权限配置（Android/iOS）

### 进行中
- 🔄 Flutter 依赖安装
- 🔄 JSON 序列化代码生成

### 待完成
- ⏳ 实时语音通话功能（WebRTC 集成）
- ⏳ 推送通知
- ⏳ 单元测试
- ⏳ 性能优化

## 注意事项

1. **Python 环境**: 需要安装 Python 3.8+
2. **Flutter 依赖**: 首次运行需要下载依赖包
3. **权限**: 移动端需要授予麦克风权限
4. **网络**: 确保前后端网络连接正常
5. **Whisper 模型**: 首次使用会自动下载语音识别模型

## 文档

- 项目总体文档: `README.md`
- 后端文档: `voice_chat_py/README.md`
- 前端文档: `voice_chat/README.md`

## 故障排除

### 后端问题
- 端口被占用: 修改 .env 中的 PORT
- 数据库错误: 删除 voice_chat.db 重启
- 依赖安装失败: 使用 pip install --upgrade pip

### 前端问题
- 依赖安装失败: `flutter clean && flutter pub get`
- JSON 序列化错误: `flutter pub run build_runner build --delete-conflicting-outputs`
- WebSocket 连接失败: 检查后端服务状态和 URL 配置
- 权限问题: 检查 AndroidManifest.xml 和 Info.plist

## 下一步

1. 完成 Flutter 依赖安装
2. 生成 JSON 序列化代码
3. 测试所有功能
4. 实现 WebRTC 实时语音通话
5. 添加单元测试
6. 性能优化和代码审查