# VoiceChat 部署指南

本指南介绍如何将 VoiceChat 应用部署到生产环境。

## 目录

- [后端部署](#后端部署)
- [前端部署](#前端部署)
- [数据库配置](#数据库配置)
- [安全配置](#安全配置)
- [监控和日志](#监控和日志)
- [性能优化](#性能优化)

## 后端部署

### 方案 1: 使用 Gunicorn + Uvicorn（推荐）

#### 安装依赖

```bash
cd voice_chat_py
pip install gunicorn
```

#### 配置 Gunicorn

创建 `gunicorn.conf.py`:

```python
import multiprocessing

bind = "0.0.0.0:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "uvicorn.workers.UvicornWorker"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 50
timeout = 30
keepalive = 2
preload_app = True
```

#### 启动服务

```bash
gunicorn -c gunicorn.conf.py main:app
```

#### 使用 Systemd 管理服务

创建 `/etc/systemd/system/voicechat.service`:

```ini
[Unit]
Description=VoiceChat Backend Service
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/path/to/VoiceChat/voice_chat_py
Environment="PATH=/path/to/VoiceChat/voice_chat_py/venv/bin"
ExecStart=/path/to/VoiceChat/voice_chat_py/venv/bin/gunicorn -c gunicorn.conf.py main:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

启动服务:

```bash
sudo systemctl daemon-reload
sudo systemctl enable voicechat
sudo systemctl start voicechat
sudo systemctl status voicechat
```

### 方案 2: 使用 Docker

#### 创建 Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建上传目录
RUN mkdir -p uploads

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["gunicorn", "-c", "gunicorn.conf.py", "main:app"]
```

#### 创建 docker-compose.yml

```yaml
version: '3.8'

services:
  backend:
    build: ./voice_chat_py
    ports:
      - "8000:8000"
    volumes:
      - ./voice_chat_py/uploads:/app/uploads
      - ./voice_chat_py/voice_chat.db:/app/voice_chat.db
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/voicechat
      - SECRET_KEY=your-secret-key
    depends_on:
      - db
    restart: always

  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=voicechat
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: always

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - backend
    restart: always

volumes:
  postgres_data:
```

#### 启动服务

```bash
docker-compose up -d
```

### 方案 3: 使用云服务

#### AWS ECS + RDS

1. 创建 RDS PostgreSQL 数据库
2. 创建 ECS 集群
3. 创建任务定义
4. 创建服务
5. 配置负载均衡器

#### Google Cloud Run

```bash
# 构建镜像
gcloud builds submit --tag gcr.io/PROJECT_ID/voicechat

# 部署
gcloud run deploy voicechat \
  --image gcr.io/PROJECT_ID/voicechat \
  --platform managed \
  --region REGION \
  --allow-unauthenticated
```

## 前端部署

### Android

#### 配置签名

1. 创建 keystore:
```bash
keytool -genkey -v -keystore release.keystore -alias voicechat -keyalg RSA -keysize 2048 -validity 10000
```

2. 配置 `android/key.properties`:
```properties
storePassword=your-password
keyPassword=your-password
keyAlias=voicechat
storeFile=/path/to/release.keystore
```

3. 配置 `android/app/build.gradle`:
```gradle
def keystorePropertiesFile = rootProject.file("key.properties")
def keystoreProperties = new Properties()
keystoreProperties.load(new FileInputStream(keystorePropertiesFile))

android {
    signingConfigs {
        release {
            keyAlias keystoreProperties['keyAlias']
            keyPassword keystoreProperties['keyPassword']
            storeFile keystoreProperties['storeFile'] ? file(keystoreProperties['storeFile']) : null
            storePassword keystoreProperties['storePassword']
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
            minifyEnabled true
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }
}
```

#### 构建 APK

```bash
cd voice_chat
flutter build apk --release
```

输出: `build/app/outputs/flutter-apk/app-release.apk`

#### 构建 App Bundle (Play Store)

```bash
flutter build appbundle --release
```

输出: `build/app/outputs/bundle/release/app-release.aab`

#### 上传到 Play Store

1. 登录 Google Play Console
2. 创建应用
3. 上传 App Bundle
4. 填写应用信息
5. 提交审核

### iOS

#### 构建发布版本

```bash
cd voice_chat
flutter build ios --release
```

#### 在 Xcode 中打包

1. 打开 `ios/Runner.xcworkspace`
2. 选择 "Any iOS Device"
3. Product > Archive
4. 分发应用

#### 上传到 App Store

1. 使用 Transporter 上传
2. 在 App Store Connect 配置应用信息
3. 提交审核

## 数据库配置

### PostgreSQL（生产环境推荐）

#### 安装 PostgreSQL

```bash
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# macOS
brew install postgresql
```

#### 创建数据库

```bash
sudo -u postgres psql
CREATE DATABASE voicechat;
CREATE USER voicechat_user WITH PASSWORD 'your-password';
GRANT ALL PRIVILEGES ON DATABASE voicechat TO voicechat_user;
\q
```

#### 更新配置

编辑 `.env`:
```env
DATABASE_URL=postgresql://voicechat_user:your-password@localhost:5432/voicechat
```

#### 运行迁移

```bash
alembic upgrade head
```

## 安全配置

### SSL/TLS 配置

#### 使用 Let's Encrypt

```bash
# 安装 Certbot
sudo apt-get install certbot python3-certbot-nginx

# 获取证书
sudo certbot --nginx -d yourdomain.com

# 自动续期
sudo certbot renew --dry-run
```

#### Nginx 配置

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /ws {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 防火墙配置

```bash
# Ubuntu (UFW)
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

### 环境变量安全

1. 使用强密码
2. 定期更换 SECRET_KEY
3. 不要将 .env 文件提交到版本控制
4. 使用密钥管理服务（AWS Secrets Manager, Azure Key Vault）

## 监控和日志

### 日志管理

#### 使用 Logrotate

创建 `/etc/logrotate.d/voicechat`:

```
/var/log/voicechat/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
    sharedscripts
    postrotate
        systemctl reload voicechat
    endscript
}
```

### 监控服务

#### Prometheus + Grafana

1. 安装 Prometheus
2. 配置目标
3. 设置 Grafana 仪表板

#### Sentry（错误追踪）

```python
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0,
)
```

## 性能优化

### 后端优化

1. **数据库连接池**
```python
engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True
)
```

2. **Redis 缓存**
```python
import redis

redis_client = redis.Redis(host='localhost', port=6379, db=0)
```

3. **CDN 加速**
- 使用 CloudFlare 或 AWS CloudFront
- 缓存静态文件

### 前端优化

1. **代码混淆**
```bash
flutter build apk --obfuscate --split-debug-info=./debug-info
```

2. **资源优化**
- 压缩图片
- 使用 WebP 格式
- 懒加载

3. **包体积优化**
```yaml
# pubspec.yaml
dependencies:
  # 只使用需要的包
```

## 备份策略

### 数据库备份

```bash
# 每日备份
0 2 * * * pg_dump -U voicechat_user voicechat | gzip > /backup/voicechat_$(date +\%Y\%m\%d).sql.gz

# 保留最近 30 天
find /backup -name "voicechat_*.sql.gz" -mtime +30 -delete
```

### 文件备份

```bash
# 同步上传文件到 S3
aws s3 sync /path/to/uploads s3://your-bucket/uploads
```

## 故障恢复

### 数据库恢复

```bash
gunzip < /backup/voicechat_20240101.sql.gz | psql -U voicechat_user voicechat
```

### 服务恢复

```bash
# 检查服务状态
sudo systemctl status voicechat

# 重启服务
sudo systemctl restart voicechat

# 查看日志
sudo journalctl -u voicechat -f
```

## 扩展性

### 水平扩展

1. 使用负载均衡器
2. 多个后端实例
3. 共享数据库
4. Redis Session 存储

### 垂直扩展

1. 增加服务器资源
2. 优化数据库查询
3. 使用缓存

## 成本优化

1. **使用 Spot 实例**（AWS）
2. **自动缩放**
3. **预留实例**
4. **监控资源使用**

---

**部署完成后，请务必:**
- 测试所有功能
- 配置监控告警
- 设置备份计划
- 定期更新依赖
- 进行安全审计