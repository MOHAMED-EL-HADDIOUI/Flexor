# Flexor Browser Extension

## Architecture

Chrome/Edge extension that detects AI and research activity.

### Features
- AI website usage tracking
- Research session detection
- Documentation reading
- Stack Overflow visits
- GitHub usage

### Data Collected (Categories Only)
- Website category (ai_tool, documentation, stackoverflow, github)
- Time spent per category
- Session start/end times
- No browsing content recorded

### Privacy
- No browsing content collected
- Only categories and timestamps
- User must enable tracking
- All data stored locally

### Build
```bash
cd extensions/chrome
npm install
npm run build
```

### Install
1. Open Chrome
2. Navigate to `chrome://extensions`
3. Enable "Developer mode"
4. Click "Load unpacked"
5. Select the `dist` folder
