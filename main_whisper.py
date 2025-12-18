"""
Main application using whisper.cpp for speech-to-text
This version uses local whisper.cpp instead of cloud API
- No internet required for STT
- No API costs
- Better privacy
- Works with Korean and other languages
- Optional translation to English via Ollama
"""

import argparse
import logging
import signal
import sys
import subprocess
import time
from whisper_transcriber import WhisperRecorder

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global recorder instance
recorder = None
translator = None
translate_mode = False


def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    global recorder, translator, translate_mode
    print("\n🛑 Shutdown signal received...")
    if recorder:
        recorder.stop_recording()
        # Transcribe and type the recorded audio
        text = recorder.transcribe()
        if text:
            final_text = text

            # Translate if in translation mode
            if translate_mode and translator:
                print(f"🎤 Korean: {text}")
                print("🔄 Translating...")
                translated = translator.translate(text)
                if translated:
                    final_text = translated
                    print(f"🇺🇸 English: {final_text}")
                else:
                    print("⚠️ Translation failed, using original text")
            else:
                print(f"📋 Text: {final_text}")

            print(f"⌨️  Typing: {final_text}")

            # Copy to clipboard
            process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
            process.communicate(final_text.encode('utf-8'))
            print("✅ Copied to clipboard")

            # Use pynput to paste directly
            time.sleep(0.3)

            try:
                from pynput.keyboard import Controller, Key
                keyboard = Controller()
                # Press Cmd+V
                keyboard.press(Key.cmd)
                keyboard.press('v')
                keyboard.release('v')
                keyboard.release(Key.cmd)
                print("✅ Pasted!")
            except Exception as e:
                print(f"❌ Paste failed: {e}")
                print("💡 Please press Cmd+V manually")
        recorder.cleanup()
    sys.exit(0)


def main():
    """Main application entry point"""
    global recorder, translator, translate_mode

    # Parse command line arguments
    parser = argparse.ArgumentParser(description="STT Typer - Speech to Text with optional translation")
    parser.add_argument(
        "-m", "--model",
        choices=["qwen3", "gemma3"],
        default="qwen3",
        help="Translation model (default: qwen3)"
    )
    parser.add_argument(
        "-t", "--translate",
        action="store_true",
        help="Enable Korean to English translation"
    )
    parser.add_argument(
        "-l", "--language",
        default="ko",
        help="Source language for STT (default: ko)"
    )
    parser.add_argument(
        "--list-models",
        action="store_true",
        help="List available translation models"
    )
    args = parser.parse_args()

    # List models and exit
    if args.list_models:
        from ollama_translator import OllamaTranslator
        OllamaTranslator.list_models()
        sys.exit(0)

    translate_mode = args.translate

    # Set up signal handlers for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    try:
        # Initialize translator if translation mode is enabled
        if translate_mode:
            from ollama_translator import OllamaTranslator, check_ollama_installed

            if not check_ollama_installed():
                print("❌ Ollama is not installed")
                print("   Install with: brew install ollama")
                sys.exit(1)

            translator = OllamaTranslator(model=args.model)
            if not translator.ensure_ollama_running():
                print("❌ Could not connect to Ollama")
                sys.exit(1)
            translator.warm_up()

        # Initialize recorder with specified language
        recorder = WhisperRecorder(language=args.language)

        print("=" * 60)
        print("🎙️  STT Typer - Whisper.cpp Edition")
        print("=" * 60)
        print("✅ Using local whisper.cpp (no internet required)")
        print(f"✅ Language: {args.language}")
        print("✅ VAD (Voice Activity Detection) enabled")

        if translate_mode:
            style_info = "custom style" if translator.style_prompt else "default"
            print(f"✅ Translation: Korean → English ({translator.model_name}, {style_info})")
        else:
            print("ℹ️  Translation: disabled (use -t to enable)")

        print("-" * 60)

        # Start recording
        recorder.start_recording()

        # Wait for user to stop recording (Ctrl+C will trigger signal handler)
        while True:
            signal.pause()

    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("\n📋 Setup instructions:")
        print("   1. Make sure whisper.cpp is installed in ./whisper.cpp/")
        print("   2. Build whisper.cpp: cd whisper.cpp && make")
        print("   3. Download model: bash ./models/download-ggml-model.sh base")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
