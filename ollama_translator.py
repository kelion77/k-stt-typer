"""
Ollama translation module for Korean to English translation
Uses local Ollama server with Qwen3 or Gemma3 models
"""

import json
import logging
import subprocess
import time
from typing import Optional, Generator

import requests

logger = logging.getLogger(__name__)

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_HEALTH_URL = "http://localhost:11434"

AVAILABLE_MODELS = {
    "qwen3": "qwen3:8b",
    "gemma3": "gemma3:12b",
}

# Default translation prompt (no style guide)
DEFAULT_PROMPT = "Translate Korean to English. Output ONLY the English translation, nothing else."


def load_style_prompt() -> Optional[str]:
    """Load custom style prompt from style_guide.py if available"""
    try:
        from style_guide import STYLE_PROMPT
        return STYLE_PROMPT
    except ImportError:
        return None


class OllamaTranslator:
    """Translates Korean text to English using Ollama"""

    def __init__(self, model: str = "qwen3"):
        """
        Initialize translator with specified model

        Args:
            model: Model key from AVAILABLE_MODELS (default: 'qwen3')
        """
        if model not in AVAILABLE_MODELS:
            raise ValueError(f"Unknown model: {model}. Available: {list(AVAILABLE_MODELS.keys())}")

        self.model_key = model
        self.model_name = AVAILABLE_MODELS[model]
        self.style_prompt = load_style_prompt()
        self.prompt_prefix = self.style_prompt if self.style_prompt else DEFAULT_PROMPT

        logger.info(f"Translator initialized with model: {self.model_name}")
        if self.style_prompt:
            logger.info("Using custom style guide")
        else:
            logger.info("Using default translation prompt")

    def ensure_ollama_running(self) -> bool:
        """Check if Ollama is running, start it if not"""
        try:
            requests.get(OLLAMA_HEALTH_URL, timeout=2)
            print("✅ Ollama connected")
            return True
        except requests.exceptions.RequestException:
            print("⏳ Starting Ollama...")
            try:
                subprocess.Popen(
                    ["ollama", "serve"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
                time.sleep(3)
                requests.get(OLLAMA_HEALTH_URL, timeout=2)
                print("✅ Ollama started")
                return True
            except Exception as e:
                print(f"❌ Failed to start Ollama: {e}")
                return False

    def warm_up(self) -> bool:
        """Warm up the model for faster first translation"""
        print(f"⏳ Warming up {self.model_name}...")
        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model_name,
                    "prompt": "Korean: 안녕\nEnglish:",
                    "stream": False,
                    "options": {
                        "num_predict": 10
                    }
                },
                timeout=60
            )
            if response.status_code == 200:
                print(f"✅ {self.model_name} ready")
                return True
            else:
                print(f"⚠️ Warm-up returned status {response.status_code}")
                return False
        except Exception as e:
            print(f"⚠️ Warm-up failed: {e}")
            return False

    def translate(self, korean_text: str) -> Optional[str]:
        """
        Translate Korean text to English (non-streaming)

        Args:
            korean_text: Korean text to translate

        Returns:
            English translation or None if error
        """
        try:
            full_prompt = f"{self.prompt_prefix}\n\nKorean: {korean_text}\nEnglish:"

            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model_name,
                    "prompt": full_prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.3,
                        "num_predict": 256
                    }
                },
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                return result.get("response", "").strip()
            else:
                logger.error(f"Translation failed with status {response.status_code}")
                return None

        except requests.exceptions.Timeout:
            logger.error("Translation timeout")
            return None
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return None

    def translate_streaming(self, korean_text: str) -> Generator[str, None, None]:
        """
        Translate Korean text to English with streaming output

        Args:
            korean_text: Korean text to translate

        Yields:
            Individual tokens as they are generated
        """
        try:
            full_prompt = f"{self.prompt_prefix}\n\nKorean: {korean_text}\nEnglish:"

            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model_name,
                    "prompt": full_prompt,
                    "stream": True,
                    "options": {
                        "temperature": 0.3,
                        "num_predict": 256
                    }
                },
                stream=True,
                timeout=30
            )

            for line in response.iter_lines():
                if line:
                    data = json.loads(line)
                    token = data.get("response", "")
                    if token:
                        yield token

        except Exception as e:
            logger.error(f"Streaming translation error: {e}")

    @staticmethod
    def list_models():
        """Print available models"""
        print("Available translation models:")
        for key, value in AVAILABLE_MODELS.items():
            print(f"  {key}: {value}")


def check_ollama_installed() -> bool:
    """Check if Ollama is installed"""
    try:
        result = subprocess.run(
            ["which", "ollama"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except Exception:
        return False


def check_model_available(model_name: str) -> bool:
    """Check if a specific model is downloaded"""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True
        )
        return model_name in result.stdout
    except Exception:
        return False
