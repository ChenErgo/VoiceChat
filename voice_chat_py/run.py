#!/usr/bin/env python3
"""
VoiceChat Backend Server
Run this script to start the server
"""

import uvicorn
from app.config import settings

if __name__ == "__main__":
    print("Starting VoiceChat Backend Server...")
    print(f"Server will run on http://{settings.host}:{settings.port}")
    print(f"API Documentation: http://{settings.host}:{settings.port}/docs")
    
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )