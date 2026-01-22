#!/bin/bash

# VoiceChat 后端服务器启动脚本

echo "=========================================="
echo "  VoiceChat Backend Server"
echo "=========================================="
echo ""

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "❌ 虚拟环境不存在，正在创建..."
    python3 -m venv venv
    echo "✓ 虚拟环境创建成功"
fi

# 激活虚拟环境
echo "📦 激活虚拟环境..."
source venv/bin/activate

# 检查依赖是否安装
echo "🔍 检查依赖..."
pip install -q -r requirements.txt
echo "✓ 依赖检查完成"

# 创建必要的目录
echo "📁 创建必要的目录..."
mkdir -p uploads/tts
echo "✓ 目录创建完成"

# 检查端口是否被占用
PORT=8000
if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1 ; then
    echo "⚠️  端口 $PORT 已被占用，正在停止旧进程..."
    kill -9 $(lsof -ti :$PORT) 2>/dev/null
    sleep 2
    echo "✓ 旧进程已停止"
fi

# 启动服务器
echo ""
echo "=========================================="
echo "🚀 启动服务器..."
echo "=========================================="
echo "服务器地址: http://0.0.0.0:$PORT"
echo "API 文档: http://0.0.0.0:$PORT/docs"
echo "=========================================="
echo ""

python run.py
