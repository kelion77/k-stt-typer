#!/bin/bash

# Install Hammerspoon for reliable global hotkeys
# Hammerspoon is free and the best tool for macOS hotkeys

echo "=================================================="
echo "🎯 Setting up WORKING global hotkey"
echo "=================================================="
echo ""
echo "Installing Hammerspoon (the ONLY reliable way)..."
echo ""

# Install Hammerspoon via Homebrew
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew not found"
    echo "Please install Homebrew first: https://brew.sh"
    exit 1
fi

echo "📦 Installing Hammerspoon..."
brew install --cask hammerspoon

# Wait for installation
sleep 2

# Create Hammerspoon config
mkdir -p ~/.hammerspoon

# Get absolute path to project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cat > ~/.hammerspoon/init.lua << EOF
-- ============================================================
-- STT Typer Hotkey Configuration
-- ============================================================
-- Hotkeys:
--   ⇧⌘, (Shift+Cmd+Comma): Korean STT (no translation)
--   ⇧⌘M (Shift+Cmd+M): Korean → English translation
--
-- To change translation model, edit line 19 below (default: qwen3)
-- ============================================================

-- Hide menu bar icon
hs.menuIcon(false)

-- State management
local isRunning = false
local projectDir = "${PROJECT_DIR}"

-- Translation model (change here: "qwen3" or "gemma3")
local translationModel = "qwen3"

-- Stop any running STT process
local function stopSTT()
    hs.task.new("/bin/bash", nil, {"-c", "pkill -f 'main_whisper.py' 2>/dev/null; rm -f /tmp/stt_whisper.pid /tmp/stt_whisper.status"}):start()
    isRunning = false
end

-- Start STT without translation
local function startSTT()
    hs.task.new("/bin/bash", nil, {projectDir .. "/toggle_whisper.sh"}):start()
    isRunning = true
end

-- Start STT with translation
local function startSTTWithTranslation()
    hs.task.new("/bin/bash", nil, {projectDir .. "/toggle_whisper.sh", "-t", "-m", translationModel}):start()
    isRunning = true
end

-- ⇧⌘, : Korean STT (no translation)
hs.hotkey.bind({"shift", "cmd"}, ",", function()
    if isRunning then
        stopSTT()
        hs.alert.show("🔇 STT Stopped")
    else
        startSTT()
        hs.alert.show("🎤 Korean STT")
    end
end)

-- ⇧⌘M : Korean → English translation
hs.hotkey.bind({"shift", "cmd"}, "M", function()
    if isRunning then
        stopSTT()
        hs.alert.show("🔇 Translation Stopped")
    else
        startSTTWithTranslation()
        hs.alert.show("🎤 Korean → English")
    end
end)

-- Cleanup on Hammerspoon shutdown
hs.shutdownCallback = function()
    stopSTT()
end
EOF

echo ""
echo "✅ Hammerspoon installed and configured!"
echo ""
echo "=================================================="
echo "📋 Next steps:"
echo "=================================================="
echo ""
echo "1. Hammerspoon will open automatically"
echo "2. Click 'Open' if prompted"
echo "3. Allow Accessibility permissions when asked"
echo "4. Look for Hammerspoon icon in menu bar (🔨)"
echo "5. Press hotkey anywhere to use STT!"
echo ""
echo "Done! Your hotkeys are configured:"
echo ""
echo "  ⇧⌘, (Shift+Cmd+Comma) : Korean STT (no translation)"
echo "  ⇧⌘M (Shift+Cmd+M)     : Korean → English translation"
echo ""
echo "To change translation model, edit ~/.hammerspoon/init.lua line 19"
echo ""
