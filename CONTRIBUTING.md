# 贡献指南

感谢您对 VoiceChat 项目的关注！我们欢迎任何形式的贡献。

## 如何贡献

### 报告问题

如果您发现了 bug 或有功能建议：

1. 检查 [Issues](../../issues) 确保问题未被报告
2. 创建新的 Issue，包含：
   - 清晰的标题
   - 详细的问题描述
   - 复现步骤
   - 预期行为
   - 实际行为
   - 环境信息（操作系统、版本等）
   - 相关日志或截图

### 提交代码

#### 1. Fork 项目

点击页面右上角的 "Fork" 按钮

#### 2. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/VoiceChat.git
cd VoiceChat
```

#### 3. 创建分支

```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/your-bug-fix
```

#### 4. 进行更改

- 遵循代码风格指南
- 添加必要的注释
- 更新相关文档
- 添加测试（如果适用）

#### 5. 提交更改

```bash
git add .
git commit -m "feat: add new feature"
# 或
git commit -m "fix: resolve issue"
```

提交消息格式遵循 [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` 新功能
- `fix:` 修复 bug
- `docs:` 文档更新
- `style:` 代码格式（不影响功能）
- `refactor:` 重构
- `test:` 测试相关
- `chore:` 构建/工具相关

#### 6. 推送到 Fork

```bash
git push origin feature/your-feature-name
```

#### 7. 创建 Pull Request

1. 访问您的 Fork 页面
2. 点击 "New Pull Request"
3. 填写 PR 描述：
   - 清晰的标题
   - 详细的变更说明
   - 相关 Issue 链接
   - 测试情况
   - 截图（如果是 UI 变更）

## 开发指南

### 后端开发

#### 环境设置

```bash
cd voice_chat_py
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 代码风格

- 遵循 PEP 8
- 使用类型提示
- 编写文档字符串
- 保持函数简洁（< 50 行）

#### 测试

```bash
pytest
```

#### 添加新 API 端点

1. 在 `app/api/` 创建新文件
2. 定义路由和处理函数
3. 添加 Pydantic 模式到 `app/schemas.py`
4. 更新 API 文档
5. 编写测试

### 前端开发

#### 环境设置

```bash
cd voice_chat
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

#### 代码风格

- 遵循 Flutter 官方指南
- 使用 `flutter analyze` 检查代码
- 使用 `flutter format` 格式化代码
- Widget 命名使用 PascalCase
- 变量命名使用 camelCase
- 常量命名使用 camelCase

#### 添加新屏幕

1. 在 `lib/screens/` 创建新文件
2. 创建 StatefulWidget 或 StatelessWidget
3. 实现布局和逻辑
4. 添加导航
5. 测试在不同设备上的显示

#### 添加新服务

1. 在 `lib/services/` 创建新文件
2. 实现业务逻辑
3. 使用 Provider 管理状态
4. 处理错误和加载状态

#### 测试

```bash
flutter test
```

## 代码审查准则

### 后端

- ✅ 代码符合 PEP 8
- ✅ 有适当的错误处理
- ✅ 有类型提示
- ✅ 有文档字符串
- ✅ 通过所有测试
- ✅ 没有安全漏洞
- ✅ 性能合理

### 前端

- ✅ 代码通过 `flutter analyze`
- ✅ 代码格式化正确
- ✅ Widget 命名规范
- ✅ 有适当的错误处理
- ✅ 响应式设计
- ✅ 性能优化（避免不必要的重建）
- ✅ 通过所有测试

## 文档

### 更新文档

当您添加新功能或更改现有功能时，请更新相关文档：

- README.md
- CHANGELOG.md
- API 文档注释
- 代码注释

### 文档风格

- 使用清晰简洁的语言
- 提供代码示例
- 包含必要的截图
- 保持文档最新

## 行为准则

### 我们的承诺

为了营造开放和友好的环境，我们承诺：

- 尊重不同的观点和经验
- 优雅地接受建设性批评
- 关注对社区最有利的事情
- 对其他社区成员表示同理心

### 不可接受的行为

- 使用性化语言或图像
- 恶意评论或人身攻击
- 公开或私下骚扰
- 未经许可发布他人的私人信息
- 其他不专业或不恰当的行为

## 获取帮助

如果您需要帮助：

1. 查看 [README.md](README.md)
2. 查看 [QUICKSTART.md](QUICKSTART.md)
3. 搜索现有的 [Issues](../../issues)
4. 创建新的 Issue 提问
5. 加入我们的讨论组

## 许可证

通过贡献代码，您同意您的贡献将根据项目的 [LICENSE](LICENSE) 许可。

## 致谢

感谢所有贡献者！

---

**再次感谢您的贡献！** 🎉