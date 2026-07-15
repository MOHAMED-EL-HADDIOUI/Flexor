# Flexor Desktop Companion

## Architecture

The desktop companion is built with Tauri (Rust backend + web frontend).

### Features
- System tray integration
- Background telemetry collection
- Offline-first sync
- Local AI processing
- Push notifications
- Challenge launch

### Tech Stack
- **Backend**: Rust (Tauri)
- **Frontend**: React/TypeScript (shared with web)
- **Storage**: SQLite (local) + PostgreSQL (synced)
- **IPC**: Tauri command system

### Data Flow
```
Desktop App → Local SQLite → Sync Engine → Backend API
     ↓
Telemetry Collector → Activity Monitor → Signal Analyzer
```

### Privacy
- All telemetry collected locally first
- User must opt-in for cloud sync
- Raw data never leaves device without consent
- Can run fully offline

### Build
```bash
cd desktop
npm install
cargo tauri build
```
