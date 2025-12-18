#!/bin/bash

# Install Ollama and download translation models
# This script sets up everything needed for Korean → English translation

echo "=================================================="
echo "🌐 Installing Ollama for Translation"
echo "=================================================="
echo ""

# Check for Homebrew
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew not found"
    echo "Please install Homebrew first: https://brew.sh"
    exit 1
fi

# Install Ollama
echo "📦 Installing Ollama..."
brew install ollama

# Start Ollama service
echo ""
echo "🚀 Starting Ollama service..."
brew services start ollama

# Wait for service to start
echo "⏳ Waiting for Ollama to start..."
sleep 5

# Verify Ollama is running
if ! curl -s http://localhost:11434 > /dev/null 2>&1; then
    echo "⚠️ Ollama not responding yet, waiting longer..."
    sleep 5
fi

# Download translation models
echo ""
echo "📥 Downloading translation models..."
echo "   This may take a while depending on your internet speed."
echo ""

echo "📦 Downloading qwen3:8b (~5GB)..."
ollama pull qwen3:8b

echo ""
echo "📦 Downloading gemma3:12b (~7GB)..."
ollama pull gemma3:12b

# Verify installation
echo ""
echo "=================================================="
echo "✅ Checking installed models..."
echo "=================================================="
ollama list

# Test translation
echo ""
echo "=================================================="
echo "🧪 Testing translation..."
echo "=================================================="
echo "Input: 안녕하세요"
echo "Expected: Hello"
echo ""
ollama run qwen3:8b "Translate to English. Output ONLY the translation: 안녕하세요"

echo ""
echo "=================================================="
echo "✅ Ollama installation complete!"
echo "=================================================="
echo ""
echo "You can now use translation mode:"
echo "  - Press ⇧⌘M (Shift+Command+M) to start Korean → English translation"
echo "  - Press ⇧⌘N (Shift+Command+N) to switch between qwen3 and gemma3"
echo ""
echo "To add more models:"
echo "  ollama pull <model-name>"
echo "  Then add to AVAILABLE_MODELS in ollama_translator.py"
echo ""
