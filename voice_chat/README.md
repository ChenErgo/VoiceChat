# VoiceChat Flutter App

Real-time voice chat mobile application built with Flutter.

## Features

- User authentication (register/login)
- Room-based chat
- Direct messaging
- Voice message recording and playback
- Real-time messaging via WebSocket
- Beautiful Material Design 3 UI
- Dark mode support
- Speech-to-text and text-to-speech integration

## Tech Stack

- **Framework**: Flutter 3.10+
- **State Management**: Provider
- **Networking**: HTTP & WebSocket
- **Audio**: record, audioplayers, flutter_sound
- **Permissions**: permission_handler
- **Storage**: shared_preferences

## Prerequisites

- Flutter SDK 3.10 or higher
- Dart 3.0 or higher
- Android Studio / Xcode (for mobile development)
- Backend server running (see voice_chat_py/README.md)

## Installation

1. **Clone the repository**:
```bash
cd voice_chat
```

2. **Install dependencies**:
```bash
flutter pub get
```

3. **Generate JSON serialization code**:
```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

4. **Configure API URL**:
   Edit `lib/utils/constants.dart` and update `baseUrl` and `wsUrl` to match your backend server address.

## Configuration

### API Configuration

Edit `lib/utils/constants.dart`:

```dart
class AppConstants {
  // Update these URLs to match your backend server
  static const String baseUrl = 'http://localhost:8000';
  static const String wsUrl = 'ws://localhost:8000/ws';
  
  // ... other constants
}
```

### Android Configuration

Permissions are already configured in `android/app/src/main/AndroidManifest.xml`:
- INTERNET
- RECORD_AUDIO
- READ/WRITE_EXTERNAL_STORAGE
- MODIFY_AUDIO_SETTINGS

### iOS Configuration

Permissions are already configured in `ios/Runner/Info.plist`:
- NSMicrophoneUsageDescription
- NSCameraUsageDescription

## Running the App

### Android

```bash
flutter run
```

Or run on specific device:
```bash
flutter devices
flutter run -d <device_id>
```

### iOS

```bash
flutter run
```

Note: You need a Mac with Xcode to run on iOS.

### Web (Experimental)

```bash
flutter run -d chrome
```

## Building for Production

### Android APK

```bash
flutter build apk --release
```

Output: `build/app/outputs/flutter-apk/app-release.apk`

### Android App Bundle (Play Store)

```bash
flutter build appbundle --release
```

### iOS

```bash
flutter build ios --release
```

Then open Xcode and archive the app.

## Project Structure

```
voice_chat/
├── lib/
│   ├── main.dart                 # App entry point
│   ├── models/                   # Data models
│   │   ├── user.dart
│   │   ├── room.dart
│   │   ├── message.dart
│   │   └── websocket_message.dart
│   ├── services/                 # Business logic & API calls
│   │   ├── auth_service.dart
│   │   ├── room_service.dart
│   │   ├── message_service.dart
│   │   ├── speech_service.dart
│   │   ├── websocket_service.dart
│   │   └── audio_service.dart
│   ├── providers/                # State management
│   │   ├── auth_provider.dart
│   │   ├── room_provider.dart
│   │   └── message_provider.dart
│   ├── screens/                  # UI screens
│   │   ├── login_screen.dart
│   │   ├── register_screen.dart
│   │   ├── home_screen.dart
│   │   ├── rooms_screen.dart
│   │   ├── chat_screen.dart
│   │   └── profile_screen.dart
│   ├── widgets/                  # Reusable widgets
│   │   ├── custom_text_field.dart
│   │   ├── message_bubble.dart
│   │   └── voice_recorder.dart
│   └── utils/                    # Utilities
│       ├── constants.dart
│       ├── api_client.dart
│       └── logger.dart
├── android/                      # Android configuration
├── ios/                          # iOS configuration
├── assets/                       # Static assets
├── pubspec.yaml                  # Dependencies
└── README.md                     # This file
```

## Key Features Implementation

### Authentication
- JWT token-based authentication
- Secure token storage using shared_preferences
- Auto-login on app restart

### Real-time Messaging
- WebSocket connection management
- Automatic reconnection
- Room-based and direct messaging

### Voice Messages
- Audio recording with permission handling
- Voice message playback
- Recording duration indicator
- Visual feedback during recording

### Speech Services
- Speech-to-text conversion (backend)
- Text-to-speech conversion (backend)

## Troubleshooting

### Build errors after adding new models

If you add new models with `@JsonSerializable()` annotation, run:

```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

### WebSocket connection issues

1. Ensure backend server is running
2. Check API URL in `constants.dart`
3. Verify network connectivity
4. Check firewall settings

### Permission denied errors

- Android: Check permissions in `AndroidManifest.xml`
- iOS: Check permissions in `Info.plist`
- Make sure to grant permissions when prompted

### Audio recording not working

1. Grant microphone permission
2. Check if another app is using the microphone
3. Test on a real device (some emulators have audio issues)

## Development

### Hot Reload

While the app is running, press `r` in the terminal to hot reload changes.

### Hot Restart

Press `R` to hot restart the app (full reload).

### Debugging

Run in debug mode:
```bash
flutter run --debug
```

View logs:
```bash
flutter logs
```

## Contributing

1. Follow Flutter style guide
2. Add comments for complex logic
3. Test on both Android and iOS if possible
4. Update documentation as needed

## License

MIT License