# VoiceChat 使用指南

## 📋 目录

1. [快速开始](#快速开始)
2. [启动后端服务器](#启动后端服务器)
3. [启动 Flutter 应用](#启动-flutter-应用)
4. [功能说明](#功能说明)
5. [常见问题](#常见问题)

---

## 🚀 快速开始

### 前置要求

- **Mac**: macOS 10.15 或更高版本
- **Python**: 3.8 或更高版本
- **Flutter**: 3.10 或更高版本
- **iOS 设备**: iOS 14 或更高版本（真机）
- **网络**: Mac 和 iOS 设备连接到同一个 WiFi

### 一键启动

#### 1. 启动后端服务器

```bash
cd voice_chat_py
./start_server.sh
```

或者手动启动：

```bash
cd voice_chat_py
source venv/bin/activate
python run.py
```

服务器将在 `http://0.0.0.0:8000` 启动

#### 2. 启动 Flutter 应用

```bash
cd voice_chat
flutter run
```

---

## 🖥️ 启动后端服务器

### 方式一：使用启动脚本（推荐）

```bash
cd voice_chat_py
./start_server.sh
```

脚本会自动：
- ✅ 检查并创建虚拟环境
- ✅ 安装依赖
- ✅ 创建必要的目录
- ✅ 检查并停止旧进程
- ✅ 启动服务器

### 方式二：手动启动

```bash
cd voice_chat_py

# 创建虚拟环境（首次运行）
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务器
python run.py
```

### 验证服务器状态

在浏览器中访问：
- **服务器状态**: http://192.168.1.6:8000
- **API 文档**: http://192.168.1.6:8000/docs

应该看到：
```json
{
  "message": "VoiceChat API",
  "version": "1.0.0",
  "docs": "/docs",
  "websocket": "/ws"
}
```

---

## 📱 启动 Flutter 应用

### 前置检查

1. **连接 iOS 设备**
   - 使用 USB 数据线连接 iOS 设备到 Mac
   - 在设备上信任此电脑

2. **检查设备**
   ```bash
   flutter devices
   ```
   应该看到您的 iOS 设备

3. **检查网络**
   - 确保 iOS 设备和 Mac 连接到同一个 WiFi
   - 在 iOS 设备浏览器中访问 http://192.168.1.6:8000

### 启动应用

```bash
cd voice_chat
flutter run
```

### 首次运行

1. **授予权限**
   - 启动时会弹出权限请求
   - **必须授予以下权限**：
     - 🎤 麦克风权限
     - 📶 本地网络权限
     - 📷 相机权限（可选）

2. **注册账户**
   - 点击"Register"
   - 填写用户名、邮箱和密码
   - 点击"Register"按钮

3. **登录**
   - 输入用户名和密码
   - 点击"Login"按钮

---

## ✨ 功能说明

### 1. 用户认证

#### 注册
- 用户名：3-20 个字符
- 邮箱：有效的邮箱地址
- 密码：至少 6 个字符

#### 登录
- 使用用户名和密码登录
- 登录成功后会自动保存 token

#### 登出
- 点击侧边栏的用户头像
- 选择"Logout"

### 2. 房间管理

#### 创建房间
- 点击"+"按钮
- 输入房间名称
- 选择房间类型
- 点击"Create"

#### 加入房间
- 在房间列表中点击房间
- 自动加入房间

#### 退出房间
- 在房间详情页点击"Leave Room"

### 3. 消息功能

#### 发送文本消息
- 在输入框中输入文本
- 点击发送按钮或按 Enter

#### 发送语音消息
- 点击麦克风图标
- 开始录音（最长 5 分钟）
- 点击停止按钮
- 自动发送语音消息

#### 播放语音消息
- 点击语音消息气泡
- 自动播放

### 4. 语音功能

#### 语音转文字
- 发送语音消息后，系统会自动转换为文字
- 在消息中显示转换结果

#### 文字转语音
- 长按消息气泡
- 选择"朗读"
- 系统会将文字转换为语音并播放

### 5. 实时通信

- 使用 WebSocket 实现实时消息推送
- 新消息即时显示
- 支持在线状态显示

---

## 🔧 常见问题

### Q1: 无法连接到服务器

**症状**: Flutter 应用显示"Connection failed"

**解决方案**:

1. 检查后端服务器是否运行
   ```bash
   lsof -i :8000
   ```

2. 检查网络连接
   - 确保 iOS 设备和 Mac 在同一个 WiFi
   - 在 iOS 设备浏览器中访问 http://192.168.1.6:8000

3. 检查权限
   - 设置 → Voice Chat → 本地网络 → 确保"允许"

4. 重新安装应用
   ```bash
   flutter clean
   flutter run
   ```

### Q2: 注册失败

**症状**: 注册时显示"Registration failed"

**解决方案**:

1. 检查用户名是否已存在
2. 检查邮箱格式是否正确
3. 检查密码长度是否足够（至少 6 位）
4. 查看后端日志获取详细错误信息

### Q3: 登录失败

**症状**: 登录时显示"Login failed"

**解决方案**:

1. 确认用户名和密码正确
2. 确认账户已成功注册
3. 检查后端服务器日志
4. 尝试重新注册

### Q4: 无法录音

**症状**: 点击麦克风图标没有反应

**解决方案**:

1. 检查麦克风权限
   - 设置 → Voice Chat → 麦克风 → 确保"允许"

2. 重新授权
   - 删除应用
   - 重新安装
   - 再次授予麦克风权限

### Q5: 语音消息无法播放

**症状**: 点击语音消息没有声音

**解决方案**:

1. 检查设备音量
2. 确认语音消息已上传成功
3. 检查网络连接
4. 重新加载消息

### Q6: 后端服务器启动失败

**症状**: 运行 `python run.py` 时报错

**解决方案**:

1. 检查端口是否被占用
   ```bash
   lsof -i :8000
   ```
   如果被占用，停止占用进程：
   ```bash
   kill -9 $(lsof -ti :8000)
   ```

2. 重新安装依赖
   ```bash
   source venv/bin/activate
   pip install -r requirements.txt --force-reinstall
   ```

3. 检查 Python 版本
   ```bash
   python3 --version
   ```
   确保是 3.8 或更高版本

### Q7: iOS 构建失败

**症状**: `flutter build ios` 报错

**解决方案**:

1. 清理构建缓存
   ```bash
   flutter clean
   rm -rf ios/Pods
   cd ios && pod install && cd ..
   ```

2. 更新 Flutter
   ```bash
   flutter upgrade
   ```

3. 检查 Xcode 版本
   - 打开 Xcode
   - Preferences → Locations
   - 确认选择了正确的 Command Line Tools

---

## 📊 API 端点

### 认证

- `POST /api/auth/register` - 注册新用户
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

### 用户

- `GET /api/users` - 获取用户列表
- `GET /api/users/{user_id}` - 获取用户详情
- `PUT /api/users/{user_id}` - 更新用户信息

### 房间

- `GET /api/rooms` - 获取房间列表
- `POST /api/rooms` - 创建房间
- `GET /api/rooms/{room_id}` - 获取房间详情
- `POST /api/rooms/{room_id}/join` - 加入房间
- `POST /api/rooms/{room_id}/leave` - 离开房间

### 消息

- `GET /api/messages` - 获取消息列表
- `POST /api/messages` - 发送消息
- `GET /api/messages/{message_id}` - 获取消息详情

### 语音

- `POST /api/speech/speech-to-text` - 语音转文字
- `POST /api/speech/text-to-speech` - 文字转语音

### 文件

- `POST /api/files/upload` - 上传文件
- `GET /api/files/{file_path}` - 下载文件

### WebSocket

- `WS /ws` - WebSocket 连接

---

## 🔐 安全建议

1. **生产环境**
   - 修改 `SECRET_KEY` 为强密码
   - 使用 HTTPS
   - 启用 CORS 保护
   - 实现速率限制

2. **密码安全**
   - 使用强密码
   - 定期更换密码
   - 不要重复使用密码

3. **网络安全**
   - 使用防火墙
   - 限制访问 IP
   - 启用日志记录

---

## 📞 技术支持

如有问题，请：
1. 查看本文档的"常见问题"部分
2. 检查后端服务器日志
3. 查看 Flutter 应用日志
4. 提交 Issue

---

## 📝 更新日志

### v1.0.0 (2026-01-22)

- ✅ 用户注册和登录
- ✅ 房间管理
- ✅ 实时消息
- ✅ 语音消息
- ✅ 语音转文字
- ✅ 文字转语音
- ✅ iOS 真机支持
- ✅ 本地网络访问

---

## 🎯 下一步计划

- [ ] WebRTC 实时语音通话
- [ ] 视频通话
- [ ] 推送通知
- [ ] 消息加密
- [ ] 群组功能
- [ ] 文件分享
- [ ] 表情包
- [ ] 消息搜索

---

**祝您使用愉快！** 🎉
