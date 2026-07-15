# Flexor VS Code Extension

## Architecture

VS Code extension that detects development activity patterns.

### Features
- Editing session tracking
- Debugging session detection
- Compile failure tracking
- AI usage monitoring
- Refactoring detection

### Data Collected (Metadata Only)
- Session start/end times
- File types edited
- Debug sessions started
- Compile errors encountered
- AI requests made
- Manual edits after AI

### Privacy
- No source code collected by default
- Only metadata and timestamps
- User can disable any tracking
- All data stored locally

### Build
```bash
cd plugins/vscode
npm install
npm run package
```

### Install
1. Open VS Code
2. Press `Ctrl+Shift+P`
3. Type "Install from VSIX"
4. Select the built `.vsix` file
