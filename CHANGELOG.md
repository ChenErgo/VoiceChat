# VoiceChat 变更日志

所有项目的重要变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-01-21

### 新增

#### 后端 (Python/FastAPI)
- ✅ 用户认证系统（注册、登录、JWT）
- ✅ 用户管理 API
- ✅ 房间管理 API（创建、加入、离开、查询）
- ✅ 消息管理 API（文本消息、语音消息）
- ✅ WebSocket 实时通信服务
- ✅ 语音转文字功能（OpenAI Whisper）
- ✅ 文字转语音功能（Edge TTS）
- ✅ 文件上传和存储服务
- ✅ SQLite 数据库支持
- ✅ API 文档（Swagger UI）
- ✅ 健康检查端点

#### 前端 (Flutter)
- ✅ Material Design 3 UI 设计
- ✅ 用户注册和登录界面
- ✅ 主页和导航
- ✅ 房间列表和创建
- ✅ 聊天界面
- ✅ 文本消息发送和接收
- ✅ 语音消息录制和播放
- ✅ WebSocket 实时消息推送
- ✅ 用户资料页面
- ✅ 深色模式支持
- ✅ 响应式布局
- ✅ 权限管理（麦克风、存储）
- ✅ Provider 状态管理
- ✅ 音频服务集成

#### 文档
- ✅ 项目 README
- ✅ 后端 README
- ✅ 前端 README
- ✅ 快速启动指南
- ✅ 部署指南
- ✅ 项目上下文文件（IFLOW.md）
- ✅ 变更日志（CHANGELOG.md）

#### 配置
- ✅ Android 权限配置
- ✅ iOS 权限配置
- ✅ 环境变量模板
- ✅ Git 忽略文件
- ✅ 启动脚本（Linux/Mac/Windows）

### 技术栈

#### 后端
- FastAPI 0.109.0
- SQLAlchemy 2.0.25
- JWT (python-jose)
- WebSocket
- OpenAI Whisper
- Edge TTS
- passlib
- pydub

#### 前端
- Flutter 3.10+
- Dart 3.0+
- Provider
- HTTP
- WebSocket Channel
- record
- audioplayers
- flutter_sound
- permission_handler
- shared_preferences

### 数据库模型

- User（用户）
- Room（房间）
- RoomMember（房间成员）
- Message（消息）

### API 端点

- `/api/auth/*` - 认证相关
- `/api/users/*` - 用户相关
- `/api/rooms/*` - 房间相关
- `/api/messages/*` - 消息相关
- `/api/speech/*` - 语音相关
- `/api/files/*` - 文件相关
- `/ws` - WebSocket 连接

### WebSocket 消息类型

- `join_room` - 加入房间
- `leave_room` - 离开房间
- `voice_call` - 语音通话
- `chat_message` - 聊天消息
- `typing` - 正在输入
- `direct_message` - 私聊消息
- `user_joined` - 用户加入
- `user_left` - 用户离开

### 已知问题

- 首次运行需要下载 Whisper 模型（约 150MB）
- Flutter 依赖安装可能需要较长时间
- 实时语音通话功能需要进一步开发（WebRTC 集成）
- 推送通知功能尚未实现

### 待办事项

- [ ] WebRTC 实时语音通话集成
- [ ] 推送通知（FCM/APNs）
- [ ] 视频通话功能
- [ ] 消息加密
- [ ] 端到端加密
- [ ] 群组管理功能
- [ ] 消息搜索
- [ ] 消息转发
- [ ] 消息撤回
- [ ] 已读回执
- [ ] 在线状态显示
- [ ] 用户头像上传
- [ ] 表情包支持
- [ ] 文件分享
- [ ] 位置分享
- [ ] 语音通话记录
- [ ] 黑名单功能
- [ ] 举报功能
- [ ] 单元测试
- [ ] 集成测试
- [ ] E2E 测试
- [ ] 性能优化
- [ ] 代码审查
- [ ] 安全审计

### 性能优化建议

- [ ] 数据库索引优化
- [ ] Redis 缓存集成
- [ ] CDN 静态资源加速
- [ ] 图片压缩和优化
- [ ] 懒加载实现
- [ ] 代码分割

### 安全改进

- [ ] HTTPS 强制使用
- [ ] 速率限制
- [ ] 输入验证增强
- [ ] SQL 注入防护
- [ ] XSS 防护
- [ ] CSRF 防护
- [ ] 敏感数据加密
- [ ] 审计日志

### 国际化

- [ ] 多语言支持
- [ ] 时区处理
- [ ] 本地化资源

### 可访问性

- [ ] 屏幕阅读器支持
- [ ] 高对比度模式
- [ ] 字体大小调整

---

## 版本说明

### 语义化版本

- **主版本号**：不兼容的 API 修改
- **次版本号**：向下兼容的功能性新增
- **修订号**：向下兼容的问题修正

### 发布流程

1. 更新 CHANGELOG.md
2. 更新版本号
3. 创建 Git 标签
4. 发布到生产环境

---

## 贡献指南

如果您想为项目做出贡献，请：

1. Fork 项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

---

## 许可证

MIT License

---

## 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 Issue
- 发送邮件
- 加入讨论组

---

**注意**: 本项目处于活跃开发中，API 和功能可能会发生变化。