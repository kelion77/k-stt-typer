# STT Typer - Whisper.cpp

**One hotkey** speech-to-text tool for Mac - supports 99+ languages

> This project is based on [vertuzz/stt-typer](https://github.com/vertuzz/stt-typer) and [whisper.cpp](https://github.com/ggml-org/whisper.cpp).

**[한국어 문서](README.ko.md)**

## Features

- **Simple hotkeys**: `⇧⌘,` for Korean STT, `⇧⌘M` for translation
- **Completely free**: Local whisper.cpp execution, no API costs
- **Privacy-first**: All processing done locally, no internet required
- **Multilingual**: Supports Korean, English, and other languages via Whisper
- **GPU acceleration**: Apple Silicon (M1/M2/M3/M4) Metal auto-enabled
- **Auto-paste**: Automatically types at cursor position
- **Korean → English Translation**: Optional translation via local Ollama (qwen3/gemma3)

## Quick Start

### Prerequisites

Before installation, ensure you have:

1. **Homebrew** installed ([https://brew.sh](https://brew.sh))
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **PortAudio** library (required for PyAudio)
   ```bash
   brew install portaudio
   ```

3. **uv** package manager (will auto-install if missing)
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

### Installation

```bash
# Clone repository
git clone https://github.com/kelion77/k-stt-typer.git
cd k-stt-typer

# Install Python dependencies (uv will auto-install if missing)
# If you see "command not found: uv", run: $HOME/.local/bin/uv sync
uv sync

# Install Whisper.cpp + models
./install_whisper.sh

# Install Hammerspoon (hotkey manager)
./setup_global_hotkey.sh
```

### Permission Setup

#### 1. Accessibility Permission (Required)
When running Hammerspoon, grant **Accessibility** permission:
- System Settings → Privacy & Security → Accessibility
- Find and enable **Hammerspoon**
- You may need to click the lock icon to make changes

#### 2. Microphone Permission (Required)
For audio recording, grant **Microphone** permission:
- System Settings → Privacy & Security → Microphone
- Find and enable **Python** or **Terminal** (depending on how you run it)
- If you see gibberish transcriptions like "is a is is", check this permission first

#### 3. Launch Hammerspoon
After installation, Hammerspoon should launch automatically. If not:
```bash
open -a Hammerspoon
```
Look for the Hammerspoon icon (🔨) in your menu bar.

### Usage

```
1. In any app (VS Code, Notes, Chrome, etc.)
2. Press ⇧⌘, once → Recording starts
3. Speak in Korean (e.g., "안녕하세요")
4. Press ⇧⌘, again → Auto-typed!
```

**Available hotkeys:**

| Hotkey | Function |
|--------|----------|
| `⇧⌘,` (Shift+Cmd+Comma) | Korean STT (no translation) |
| `⇧⌘M` (Shift+Cmd+M) | Korean → English translation |

## How It Works

```
⇧⌘, (Hammerspoon)
  ↓
toggle_whisper.sh
  ↓
main_whisper.py (recording)
  ↓
⇧⌘, (stop)
  ↓
Whisper.cpp (transcription)
  ↓
pynput (Cmd+V auto-paste)
  ↓
Typed at cursor!
```

## Key Files

```
k-stt-typer/
├── main_whisper.py           # Main app (record + transcribe + paste)
├── whisper_transcriber.py    # Whisper.cpp integration module
├── ollama_translator.py      # Ollama translation module
├── style_guide.py            # Translation style customization
├── toggle_whisper.sh         # Toggle script (supports -t for translation)
├── install_whisper.sh        # Whisper.cpp installer
├── install_ollama.sh         # Ollama + translation models installer
├── setup_global_hotkey.sh    # Hammerspoon installer
└── whisper.cpp/              # Whisper.cpp (local STT)
    ├── models/
    │   ├── ggml-base.bin           # Whisper model (141MB)
    │   └── ggml-silero-v5.1.2.bin  # VAD model
    └── build/bin/whisper-cli       # CLI tool
```

## Usage Examples

### Writing comments in VS Code
```
1. Place cursor at comment position
2. ⇧⌘,
3. "This function handles user authentication"
4. ⇧⌘,
→ // This function handles user authentication
```

### Long sentences in Notes
```
1. ⇧⌘,
2. "Today's tasks are writing project documentation, attending team meeting, and completing code review"
3. ⇧⌘,
→ Full sentence auto-typed!
```

## Changing Hotkey

The default hotkeys are `⇧⌘,` (Korean STT) and `⇧⌘M` (Translation). To change:

1. **Open Hammerspoon configuration**:
   ```bash
   open ~/.hammerspoon/init.lua
   ```

2. **Edit the hotkey binding**:
   ```lua
   -- Current: Shift + Cmd + ,
   hs.hotkey.bind({"shift", "cmd"}, ",", function()

   -- Examples:
   -- Ctrl + Alt + Space
   hs.hotkey.bind({"ctrl", "alt"}, "space", function()

   -- F13 key (no modifiers)
   hs.hotkey.bind({}, "f13", function()
   ```

3. **Reload Hammerspoon**:
   ```bash
   open -g hammerspoon://reload
   ```

### Available Modifier Keys
- `cmd` - Command (⌘)
- `ctrl` - Control (⌃)
- `alt` - Option (⌥)
- `shift` - Shift (⇧)
- Combine multiple: `{"cmd", "shift", "ctrl"}`

### Available Keys
- Letters: `"a"`, `"b"`, `"c"`, etc.
- Function keys: `"f1"`, `"f2"`, ..., `"f20"`
- Special: `"space"`, `"return"`, `"escape"`, `"tab"`, `","`
- See [Hammerspoon key codes](https://www.hammerspoon.org/docs/hs.hotkey.html) for full list

## Language Configuration

The language is configured in [main_whisper.py:70](main_whisper.py#L70).

### Current Setting: Korean
```python
recorder = WhisperRecorder(language="ko")
```

### Changing Language

Edit [main_whisper.py](main_whisper.py):

```python
# For English only
recorder = WhisperRecorder(language="en")

# For auto-detection (recommended for multilingual use)
recorder = WhisperRecorder(language="auto")

# For Japanese
recorder = WhisperRecorder(language="ja")

# For Chinese
recorder = WhisperRecorder(language="zh")
```

### Important Notes

1. **Language-locked mode** (`language="ko"`):
   - Whisper will ALWAYS try to transcribe in Korean
   - English speech → Korean phonetic transcription (incorrect)
   - Fast and accurate for single language use

2. **Auto-detection mode** (`language="auto"`):
   - Whisper detects the spoken language automatically
   - Works for multilingual users
   - Slightly slower than language-locked mode

3. **Translation is NOW supported** (optional):
   - Use `⇧⌘M` to enable Korean → English translation mode
   - Requires Ollama with qwen3 or gemma3 model
   - See [Translation Setup](#korean--english-translation-optional) below

### Supported Languages

Whisper supports 99+ languages including:
- Korean (ko), English (en), Japanese (ja), Chinese (zh)
- Spanish (es), French (fr), German (de), Russian (ru)
- And many more...

See [whisper.cpp language codes](https://github.com/ggml-org/whisper.cpp) for full list.

## Korean → English Translation (Optional)

This feature allows you to speak in Korean and automatically type English text.

### Translation Architecture

```
⇧⌘M (Hammerspoon)
  ↓
toggle_whisper.sh -t -m qwen3
  ↓
main_whisper.py --translate
  ↓
🎤 Record Korean speech
  ↓
Whisper.cpp (Korean transcription)
  ↓
Ollama (qwen3/gemma3 translation)
  ↓
English text auto-typed!
```

### Translation Setup

#### 1. Install Ollama and Models

```bash
# Run the installation script
./install_ollama.sh
```

This will:
- Install Ollama via Homebrew
- Start Ollama service
- Download qwen3:8b (~5GB) and gemma3:12b (~7GB)

Or manually:
```bash
brew install ollama
brew services start ollama
ollama pull qwen3:8b
ollama pull gemma3:12b
```

#### 2. Update Hammerspoon Hotkeys

If you already have Hammerspoon configured, re-run the setup:
```bash
./setup_global_hotkey.sh
```

Or manually add to `~/.hammerspoon/init.lua` and reload config.

### Translation Hotkey

| Hotkey | Function |
|--------|----------|
| `⇧⌘M` | Toggle Korean → English translation mode |

**Default model**: `qwen3:8b`

### Translation Usage

```
1. In any app (VS Code, Slack, etc.)
2. Press ⇧⌘M → Translation mode starts
3. Speak in Korean: "안녕하세요, 오늘 회의 시간이 어떻게 되나요?"
4. Press ⇧⌘M again → English is typed!
   → "Hello, what time is the meeting today?"
```

### Customizing Translation Style

Edit `style_guide.py` to customize the translation style:

```python
STYLE_PROMPT = """You translate Korean to English matching this style:

STYLE:
- Direct, concise, no unnecessary words
- Technical terms unchanged (API, auth, etc.)
- Casual professional tone

EXAMPLES:
Korean: 그거 API 엔드포인트 수정해야 될 것 같아요
English: We probably need to fix that API endpoint

Output ONLY the English translation, nothing else."""
```

Set `STYLE_PROMPT = None` to use the default translation prompt.

### Ollama Model Management

#### Model Storage Location
Ollama models are stored at:
```
~/.ollama/models/
```

#### List Installed Models
```bash
ollama list
```

Example output:
```
NAME          ID              SIZE      MODIFIED
gemma3:12b    f4031aab637d    8.1 GB    2 hours ago
qwen3:8b      500a1f067a9f    5.2 GB    2 hours ago
```

#### Delete a Model
```bash
# Delete specific model
ollama rm gemma3:12b

# Verify deletion
ollama list
```

#### Clean All Ollama Cache
To delete all models and cache:
```bash
# Stop Ollama service
brew services stop ollama

# Delete models directory (WARNING: deletes all models)
rm -rf ~/.ollama

# Restart service
brew services start ollama
```

### Changing Translation Model

Edit `~/.hammerspoon/init.lua` line 19:
```lua
-- Change "qwen3" to "gemma3" or other model
local translationModel = "qwen3"
```

Then reload Hammerspoon:
```bash
open -g hammerspoon://reload
```

### Adding More Models

1. Download a new model:
   ```bash
   ollama pull llama3:8b
   ```

2. Add to `ollama_translator.py`:
   ```python
   AVAILABLE_MODELS = {
       "qwen3": "qwen3:8b",
       "gemma3": "gemma3:12b",
       "llama3": "llama3:8b",  # Add new model
   }
   ```

3. Update `~/.hammerspoon/init.lua`:
   ```lua
   local translationModel = "llama3"
   ```

### Translation Troubleshooting

#### Ollama not connecting
```bash
# Check Ollama status
brew services list | grep ollama

# Restart Ollama
brew services restart ollama

# Test connection
curl http://localhost:11434
```

#### Translation is slow
- First translation after model switch takes longer (model loading)
- Use qwen3:8b for faster responses (smaller model)
- Ensure Ollama is warmed up before heavy use

#### Model not found
```bash
# List installed models
ollama list

# Pull missing model
ollama pull qwen3:8b
```

## Troubleshooting

### Gibberish or incorrect transcriptions (e.g., "is a is is is")

If you get nonsensical results instead of your speech:

1. **Check Microphone Permission** (most common issue)
   - System Settings → Privacy & Security → Microphone
   - Enable **Python** or **Terminal**
   - Restart the app after granting permission

2. **Test microphone is working**
   - Try recording in Voice Memos app
   - Check input level in System Settings → Sound → Input

3. **Check logs for errors**
   ```bash
   tail -f /tmp/stt_whisper.log
   ```

### Installation Issues

#### `command not found: uv`
The uv package manager was not found in PATH. Use the full path:
```bash
$HOME/.local/bin/uv sync
```

Or add it to your PATH:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

#### `fatal error: 'portaudio.h' file not found`
PyAudio build failed due to missing PortAudio library:
```bash
brew install portaudio
uv sync  # Retry installation
```

### Performance Issues (Intel Macs)

**Note**: This tool works best on Apple Silicon Macs (M1/M2/M3/M4) with Metal GPU acceleration.

If you're on an **Intel Mac** and experiencing slow transcription:
- CPU-only processing is slower (no Metal GPU support)
- Consider using the `base` model instead of `small` for faster processing
- Transcription may take 5-10 seconds instead of 1-2 seconds

To switch to base model:
```bash
# 1. Download base model
cd whisper.cpp
bash ./models/download-ggml-model.sh base

# 2. Edit whisper_transcriber.py line 27
# Change: WHISPER_MODEL = WHISPER_CPP_DIR / "models" / "ggml-base.bin"
```

### Microphone icon stays on

If the orange microphone icon doesn't disappear after stopping:

```bash
# Run emergency stop script
./stop_all.sh
```

**Cause**: Duplicate processes or improper termination
**Solution**: The script cleans up all processes and removes the microphone icon

Manual check:
```bash
# Check running processes
ps aux | grep main_whisper

# Manual termination
pkill -9 -f main_whisper.py
rm -f /tmp/stt_whisper.pid
```

### Auto-paste not working
→ System Settings → Privacy & Security → Accessibility
→ Enable **Hammerspoon**

### Low transcription accuracy
→ Speak close to microphone in quiet environment
→ Check microphone permission (see above)
→ Or use larger model (small, medium)

### Hammerspoon not launching
```bash
# Launch manually
open -a Hammerspoon

# Check if installed
ls -la /Applications/Hammerspoon.app
```

### View logs
```bash
# Main log
tail -f /tmp/stt_whisper.log

# Toggle debug log
tail -f /tmp/stt_whisper_toggle_debug.log
```

## Model Comparison

| Model | Size | Speed | Accuracy | Recommendation |
|-------|------|-------|----------|----------------|
| base | 141MB | Fast | Good | When speed matters |
| **small** | **466MB** | **Medium** | **Excellent** | **Currently in use** |
| medium | 1.5GB | Slow | Best | Maximum accuracy |

### Changing Models

To switch to a different model:
```bash
# 1. Download model
cd whisper.cpp
bash ./models/download-ggml-model.sh medium  # or base, large

# 2. Edit whisper_transcriber.py
# WHISPER_MODEL = WHISPER_CPP_DIR / "models" / "ggml-medium.bin"
```

## Core Technologies

1. **Whisper.cpp** - C++ port of OpenAI Whisper
   - Metal GPU acceleration (M1/M2/M3/M4 auto-detection)
   - 3-4x faster than CPU-only
2. **Hammerspoon** - macOS automation, global hotkeys
3. **pynput** - Python keyboard control, auto-paste
4. **VAD (Voice Activity Detection)** - Automatic voice detection

## GPU Acceleration Check

Check in execution logs:
```bash
tail -f /tmp/stt_whisper.log | grep -i "gpu\|metal"
```

If GPU is successfully in use:
```
use gpu    = 1
GPU name:   Apple M3 Max
ggml_metal_device_init: ...
```

## License

MIT License

## Credits and References

### Based On
- [**vertuzz/stt-typer**](https://github.com/vertuzz/stt-typer) - Original project (Google Gemini API based)
- [**whisper.cpp**](https://github.com/ggml-org/whisper.cpp) - C++ port of OpenAI Whisper (local execution)

### Tools Used
- [Hammerspoon](https://www.hammerspoon.org/) - macOS automation and global hotkeys
- [pynput](https://pypi.org/project/pynput/) - Python keyboard control
