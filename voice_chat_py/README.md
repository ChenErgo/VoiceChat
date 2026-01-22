# VoiceChat Backend

Real-time voice chat application backend built with FastAPI, WebSocket, and AI speech services.

## Features

- User authentication (JWT)
- Real-time messaging via WebSocket
- Voice message recording and playback
- Speech-to-text conversion (OpenAI Whisper)
- Text-to-speech conversion (Edge TTS)
- Room-based chat
- Direct messaging
- File upload handling

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (with SQLAlchemy ORM)
- **Authentication**: JWT (python-jose)
- **WebSocket**: Built-in FastAPI WebSocket support
- **Speech Processing**:
  - OpenAI Whisper (Speech-to-Text)
  - Edge TTS (Text-to-Speech)
- **Audio Processing**: pydub

## Installation

### Prerequisites

- Python 3.8 or higher
- pip

### Setup

1. Clone the repository:
```bash
cd voice_chat_py
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Create uploads directory:
```bash
mkdir -p uploads
```

## Configuration

Edit the `.env` file:

```env
# Database
DATABASE_URL=sqlite:///./voice_chat.db

# JWT
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Server
HOST=0.0.0.0
PORT=8000

# File Upload
UPLOAD_DIR=./uploads
MAX_UPLOAD_SIZE=10485760

# OpenAI API (optional, for enhanced speech features)
OPENAI_API_KEY=your-openai-api-key-here
```

## Running the Server

### Using the start script (Recommended)

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Windows:**
```bash
start.bat
```

### Manual start

```bash
# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the server
python run.py
```

The server will start on `http://0.0.0.0:8000`

## API Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get access token
- `GET /api/auth/me` - Get current user info

### Users
- `GET /api/users` - Get list of users
- `GET /api/users/{user_id}` - Get user by ID

### Rooms
- `GET /api/rooms` - Get list of rooms
- `POST /api/rooms` - Create a new room
- `GET /api/rooms/{room_id}` - Get room by ID
- `POST /api/rooms/{room_id}/join` - Join a room
- `POST /api/rooms/{room_id}/leave` - Leave a room
- `GET /api/rooms/{room_id}/members` - Get room members

### Messages
- `POST /api/messages` - Send a message (text or voice)
- `GET /api/messages/direct/{user_id}` - Get direct messages
- `GET /api/messages/room/{room_id}` - Get room messages

### Speech
- `POST /api/speech/speech-to-text` - Convert speech to text
- `POST /api/speech/text-to-speech` - Convert text to speech

### Files
- `GET /api/files/{file_path:path}` - Get uploaded file

### WebSocket
- `WS /ws?token={access_token}` - Real-time WebSocket connection

## WebSocket Message Types

- `join_room` - Join a chat room
- `leave_room` - Leave a chat room
- `voice_call` - Voice call signaling
- `chat_message` - Send chat message
- `typing` - Typing indicator
- `direct_message` - Send direct message

## Project Structure

```
voice_chat_py/
├── app/
│   ├── __init__.py
│   ├── config.py          # Configuration settings
│   ├── database.py        # Database connection
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── auth.py            # Authentication utilities
│   ├── utils.py           # Utility functions
│   ├── speech.py          # Speech processing services
│   ├── websocket.py       # WebSocket connection manager
│   └── api/
│       ├── __init__.py
│       ├── auth.py        # Authentication endpoints
│       ├── users.py       # User endpoints
│       ├── rooms.py       # Room endpoints
│       ├── messages.py    # Message endpoints
│       ├── speech.py      # Speech endpoints
│       └── files.py       # File serving
├── main.py                # FastAPI application
├── run.py                 # Server entry point
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md             # This file
```

## Development

### Running tests

```bash
pytest
```

### Database migrations

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Troubleshooting

### Port already in use
If port 8000 is already in use, change the `PORT` variable in `.env` file.

### Permission denied
Make sure the `uploads` directory has write permissions:
```bash
chmod 755 uploads
```

### Whisper model download
The first time you use speech-to-text, the Whisper model will be downloaded automatically. This may take a few minutes depending on your internet connection.

## License

MIT License