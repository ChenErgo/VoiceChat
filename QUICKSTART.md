# VoiceChat 快速启动指南

本指南将帮助您在 5 分钟内启动 VoiceChat 应用。

## 前置要求检查

在开始之前，请确保已安装以下软件：

- Python 3.8 或更高版本
- Flutter SDK 3.10 或更高版本
- Android Studio 或 Xcode（用于移动开发）

### 检查安装

```bash
# 检查 Python
python3 --version

# 检查 Flutter
flutter --version

# 检查 Flutter 设备
flutter devices
```

## 第一步：启动后端服务（2 分钟）

```bash
# 进入后端目录
cd voice_chat_py

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# Mac/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env

# 编辑 .env 文件（可选，使用默认配置即可）
# nano .env  # 或使用其他编辑器

# 启动服务器
python run.py
```

**✅ 成功标志**: 看到 "Uvicorn running on http://0.0.0.0:8000"

后端服务现在运行在: `http://localhost:8000`
API 文档: `http://localhost:8000/docs`

## 第二步：启动 Flutter 应用（3 分钟）

**保持后端服务运行**，打开新的终端窗口：

```bash
# 进入前端目录
cd voice_chat

# 安装依赖（首次运行需要 2-3 分钟）
flutter pub get

# 生成 JSON 序列化代码
flutter pub run build_runner build --delete-conflicting-outputs

# 运行应用
flutter run
```

**✅ 成功标志**: 应用在模拟器或真机上启动

## 第三步：测试应用

### 1. 注册用户
- 点击 "Register"
- 填写用户名、邮箱和密码
- 点击 "Register" 按钮

### 2. 登录
- 使用刚才注册的用户名和密码登录
- 登录成功后将进入主页

### 3. 创建聊天室
- 点击右下角的 "+" 按钮
- 输入房间名称（例如："测试房间"）
- 点击 "Create"

### 4. 发送文本消息
- 点击刚创建的房间
- 在底部输入框输入消息
- 点击发送按钮

### 5. 发送语音消息
- 点击底部的麦克风图标
- 按住开始录音
- 松开发送语音消息
- 点击语音消息播放

## 常见问题

### 问题 1: Python 未找到
**解决方案**:
```bash
# macOS
brew install python3

# Ubuntu/Debian
sudo apt-get install python3

# Windows
# 从 https://python.org 下载安装
```

### 问题 2: Flutter 依赖安装缓慢
**解决方案**:
```bash
# 使用国内镜像
export PUB_HOSTED_URL=https://pub.flutter-io.cn
export FLUTTER_STORAGE_BASE_URL=https://storage.flutter-io.cn
flutter pub get
```

### 问题 3: 端口 8000 被占用
**解决方案**:
编辑 `voice_chat_py/.env` 文件，修改 PORT 配置：
```env
PORT=8001
```

### 问题 4: 权限被拒绝
**解决方案**:
- Android: 在设置中手动授予麦克风权限
- iOS: 在设置中找到应用，授予麦克风权限

### 问题 5: WebSocket 连接失败
**解决方案**:
1. 确保后端服务正在运行
2. 检查 `lib/utils/constants.dart` 中的 URL 配置
3. 确保设备可以访问 `http://localhost:8000`

### 问题 6: JSON 序列化错误
**解决方案**:
```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

## 开发模式

### 后端热重载
后端服务器已配置自动重载，修改代码后会自动重启。

### 前端热重载
在运行 `flutter run` 的终端中：
- 按 `r` - 热重载（快速）
- 按 `R` - 热重启（完全重载）
- 按 `q` - 退出

## 生产部署

### 后端部署

```bash
# 使用 Gunicorn（推荐）
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000

# 或使用 Docker
docker build -t voicechat-backend .
docker run -p 8000:8000 voicechat-backend
```

### 前端部署

```bash
# Android APK
flutter build apk --release

# Android App Bundle (Play Store)
flutter build appbundle --release

# iOS
flutter build ios --release
# 然后在 Xcode 中打包
```

## 下一步

- 阅读完整文档: `README.md`
- 查看 API 文档: `http://localhost:8000/docs`
- 探索代码结构
- 自定义主题和样式
- 添加新功能

## 获取帮助

如果遇到问题：
1. 查看项目 README.md
2. 检查后端日志
3. 检查 Flutter 日志: `flutter logs`
4. 提交 Issue

## 性能优化建议

### 后端
- 使用 PostgreSQL 替代 SQLite（生产环境）
- 启用 Redis 缓存
- 配置 Nginx 反向代理
- 启用 HTTPS

### 前端
- 使用代码分割
- 优化图片资源
- 启用混淆
- 使用 ProGuard（Android）

## 安全建议

1. **修改默认密钥**: 更改 `.env` 中的 `SECRET_KEY`
2. **启用 HTTPS**: 生产环境必须使用 HTTPS
3. **输入验证**: 所有用户输入都应验证
4. **速率限制**: 防止 API 滥用
5. **定期更新**: 保持依赖包最新

---

**祝您使用愉快！** 🎉