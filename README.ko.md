# STT Typer - Whisper.cpp

Mac에서 **단축키 하나로** 음성을 텍스트로 변환하는 도구 - 99개 이상 언어 지원

> 이 프로젝트는 [vertuzz/stt-typer](https://github.com/vertuzz/stt-typer)와 [whisper.cpp](https://github.com/ggml-org/whisper.cpp)를 기반으로 만들어졌습니다.

**[English Documentation](README.md)**

## 특징

- **간단한 단축키**: `⇧⌘,` 한국어 STT, `⇧⌘M` 번역
- **완전 무료**: Whisper.cpp 로컬 실행, API 비용 없음
- **프라이버시**: 모든 처리가 로컬에서, 인터넷 불필요
- **다국어 지원**: 99개 이상 언어 지원 (한국어, 영어, 일본어, 중국어 등)
- **GPU 가속**: Apple Silicon (M1/M2/M3/M4) Metal 자동 활성화
- **자동 붙여넣기**: 커서 위치에 자동 입력
- **한국어 → 영어 번역**: 로컬 Ollama를 통한 선택적 번역 기능 (qwen3/gemma3)

## 빠른 시작

### 사전 요구사항

설치 전에 다음을 준비해주세요:

1. **Homebrew** 설치 ([https://brew.sh](https://brew.sh))
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **PortAudio** 라이브러리 (PyAudio에 필수)
   ```bash
   brew install portaudio
   ```

3. **uv** 패키지 매니저 (없으면 자동 설치됨)
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

### 설치

```bash
# 저장소 클론
git clone https://github.com/kelion77/k-stt-typer.git
cd k-stt-typer

# Python 의존성 설치 (uv가 없으면 자동 설치됨)
# "command not found: uv" 에러가 나면: $HOME/.local/bin/uv sync 실행
uv sync

# Whisper.cpp + 모델 설치
./install_whisper.sh

# Hammerspoon (단축키) 설치
./setup_global_hotkey.sh
```

### 권한 설정

#### 1. 접근성 권한 (필수)
Hammerspoon 실행 시 **접근성 권한** 부여:
- 시스템 설정 → 개인 정보 보호 및 보안 → 손쉬운 사용
- **Hammerspoon** 찾아서 활성화
- 자물쇠 아이콘을 클릭해 변경 권한 필요할 수 있음

#### 2. 마이크 권한 (필수)
음성 녹음을 위해 **마이크 권한** 부여:
- 시스템 설정 → 개인 정보 보호 및 보안 → 마이크
- **Python** 또는 **터미널** 활성화 (실행 방식에 따라)
- "is a is is" 같은 이상한 결과가 나온다면 이 권한을 먼저 확인하세요

#### 3. Hammerspoon 실행
설치 후 Hammerspoon이 자동으로 실행됩니다. 안 되면:
```bash
open -a Hammerspoon
```
메뉴 바에서 Hammerspoon 아이콘(🔨)을 확인하세요.

### 사용

```
1. 아무 앱에서나 (VS Code, Notes, Chrome 등)
2. ⇧⌘, 한 번 → 녹음 시작
3. 한국어로 말하기 (예: "안녕하세요")
4. ⇧⌘, 다시 → 자동으로 입력됨!
```

**사용 가능한 단축키:**

| 단축키 | 기능 |
|--------|------|
| `⇧⌘,` (Shift+Cmd+Comma) | 한국어 STT (번역 없음) |
| `⇧⌘M` (Shift+Cmd+M) | 한국어 → 영어 번역 |

## 작동 방식

```
⇧⌘, (Hammerspoon)
  ↓
toggle_whisper.sh
  ↓
main_whisper.py (녹음)
  ↓
⇧⌘, (중지)
  ↓
Whisper.cpp (한글 전사)
  ↓
pynput (Cmd+V 자동 실행)
  ↓
커서 위치에 입력!
```

## 주요 파일

```
k-stt-typer/
├── main_whisper.py           # 메인 앱 (녹음 + 전사 + 붙여넣기)
├── whisper_transcriber.py    # Whisper.cpp 통합 모듈
├── ollama_translator.py      # Ollama 번역 모듈
├── style_guide.py            # 번역 스타일 커스터마이징
├── toggle_whisper.sh         # 토글 스크립트 (번역 모드 -t 지원)
├── install_whisper.sh        # Whisper.cpp 설치
├── install_ollama.sh         # Ollama + 번역 모델 설치
├── setup_global_hotkey.sh    # Hammerspoon 설치
└── whisper.cpp/              # Whisper.cpp (로컬 STT)
    ├── models/
    │   ├── ggml-base.bin           # Whisper 모델 (141MB)
    │   └── ggml-silero-v5.1.2.bin  # VAD 모델
    └── build/bin/whisper-cli       # CLI 도구
```

## 단축키 변경

기본 단축키는 `⇧⌘,` (한국어 STT)와 `⇧⌘M` (번역)입니다. 변경하려면:

1. **Hammerspoon 설정 파일 열기**:
   ```bash
   open ~/.hammerspoon/init.lua
   ```

2. **단축키 바인딩 수정**:
   ```lua
   -- 현재: Shift + Cmd + ,
   hs.hotkey.bind({"shift", "cmd"}, ",", function()

   -- 예시:
   -- Ctrl + Alt + Space
   hs.hotkey.bind({"ctrl", "alt"}, "space", function()

   -- F13 키 (수식키 없이)
   hs.hotkey.bind({}, "f13", function()
   ```

3. **Hammerspoon 재시작**:
   ```bash
   open -g hammerspoon://reload
   ```

### 사용 가능한 수식키
- `cmd` - Command (⌘)
- `ctrl` - Control (⌃)
- `alt` - Option (⌥)
- `shift` - Shift (⇧)
- 여러 개 조합: `{"cmd", "shift", "ctrl"}`

### 사용 가능한 키
- 문자: `"a"`, `"b"`, `"c"` 등
- 펑션키: `"f1"`, `"f2"`, ..., `"f20"`
- 특수키: `"space"`, `"return"`, `"escape"`, `"tab"`, `","`
- 전체 목록: [Hammerspoon 키 코드](https://www.hammerspoon.org/docs/hs.hotkey.html)

## 언어 설정

언어는 [main_whisper.py:70](main_whisper.py#L70)에서 설정됩니다.

### 현재 설정: 한국어
```python
recorder = WhisperRecorder(language="ko")
```

### 언어 변경 방법

[main_whisper.py](main_whisper.py) 파일을 수정하세요:

```python
# 영어 전용
recorder = WhisperRecorder(language="en")

# 자동 감지 (다국어 사용자에게 추천)
recorder = WhisperRecorder(language="auto")

# 일본어
recorder = WhisperRecorder(language="ja")

# 중국어
recorder = WhisperRecorder(language="zh")
```

### 중요 사항

1. **언어 고정 모드** (`language="ko"`):
   - Whisper가 항상 한국어로 전사 시도
   - 영어로 말해도 → 한국어 음성 전사 (부정확)
   - 단일 언어 사용 시 빠르고 정확

2. **자동 감지 모드** (`language="auto"`):
   - Whisper가 말한 언어를 자동으로 감지
   - 다국어 사용자에게 적합
   - 언어 고정 모드보다 약간 느림

3. **번역 기능 지원** (선택):
   - `⇧⌘M`으로 한국어 → 영어 번역 모드 활성화
   - Ollama와 qwen3 또는 gemma3 모델 필요
   - 아래 [번역 기능 설정](#한국어--영어-번역-선택) 참조

### 지원 언어

Whisper는 99개 이상의 언어를 지원합니다:
- 한국어(ko), 영어(en), 일본어(ja), 중국어(zh)
- 스페인어(es), 프랑스어(fr), 독일어(de), 러시아어(ru)
- 그 외 다수...

전체 목록은 [whisper.cpp 언어 코드](https://github.com/ggml-org/whisper.cpp)를 참조하세요.

## 한국어 → 영어 번역 (선택)

이 기능을 사용하면 한국어로 말하고 영어 텍스트를 자동으로 입력할 수 있습니다.

### 번역 아키텍처

```
⇧⌘M (Hammerspoon)
  ↓
toggle_whisper.sh -t -m qwen3
  ↓
main_whisper.py --translate
  ↓
🎤 한국어 음성 녹음
  ↓
Whisper.cpp (한국어 전사)
  ↓
Ollama (qwen3/gemma3 번역)
  ↓
영어 텍스트 자동 입력!
```

### 번역 기능 설정

#### 1. Ollama 및 모델 설치

```bash
# 설치 스크립트 실행
./install_ollama.sh
```

이 스크립트가 실행하는 것:
- Homebrew를 통해 Ollama 설치
- Ollama 서비스 시작
- qwen3:8b (~5GB), gemma3:12b (~7GB) 다운로드

수동 설치:
```bash
brew install ollama
brew services start ollama
ollama pull qwen3:8b
ollama pull gemma3:12b
```

#### 2. Hammerspoon 단축키 업데이트

이미 Hammerspoon이 설치되어 있다면 다시 설정:
```bash
./setup_global_hotkey.sh
```

또는 `~/.hammerspoon/init.lua`에 수동으로 추가하고 설정 리로드.

### 번역 단축키

| 단축키 | 기능 |
|--------|------|
| `⇧⌘M` | 한국어 → 영어 번역 모드 토글 |

**기본 모델**: `qwen3:8b`

### 번역 사용법

```
1. 아무 앱에서 (VS Code, Slack 등)
2. ⇧⌘M → 번역 모드 시작
3. 한국어로 말하기: "안녕하세요, 오늘 회의 시간이 어떻게 되나요?"
4. ⇧⌘M 다시 → 영어가 입력됨!
   → "Hello, what time is the meeting today?"
```

### 번역 스타일 커스터마이징

`style_guide.py`를 수정하여 번역 스타일을 변경할 수 있습니다:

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

기본 번역 프롬프트를 사용하려면 `STYLE_PROMPT = None`으로 설정하세요.

### Ollama 모델 관리

#### 모델 저장 위치
Ollama 모델은 다음 위치에 저장됩니다:
```
~/.ollama/models/
```

#### 설치된 모델 목록 보기
```bash
ollama list
```

출력 예시:
```
NAME          ID              SIZE      MODIFIED
gemma3:12b    f4031aab637d    8.1 GB    2 hours ago
qwen3:8b      500a1f067a9f    5.2 GB    2 hours ago
```

#### 모델 삭제하기
```bash
# 특정 모델 삭제
ollama rm gemma3:12b

# 모델 삭제 후 확인
ollama list
```

#### 전체 Ollama 캐시 정리
모든 모델과 캐시를 삭제하려면:
```bash
# Ollama 서비스 중지
brew services stop ollama

# 모델 디렉토리 삭제 (주의: 모든 모델 삭제됨)
rm -rf ~/.ollama

# 서비스 재시작
brew services start ollama
```

### 번역 모델 변경

`~/.hammerspoon/init.lua` 19번째 줄 수정:
```lua
-- "qwen3"을 "gemma3" 또는 다른 모델로 변경
local translationModel = "qwen3"
```

변경 후 Hammerspoon 리로드:
```bash
open -g hammerspoon://reload
```

### 모델 추가하기

1. 새 모델 다운로드:
   ```bash
   ollama pull llama3:8b
   ```

2. `ollama_translator.py`에 추가:
   ```python
   AVAILABLE_MODELS = {
       "qwen3": "qwen3:8b",
       "gemma3": "gemma3:12b",
       "llama3": "llama3:8b",  # 새 모델 추가
   }
   ```

3. `~/.hammerspoon/init.lua` 수정:
   ```lua
   local translationModel = "llama3"
   ```

### 번역 문제 해결

#### Ollama 연결 안 됨
```bash
# Ollama 상태 확인
brew services list | grep ollama

# Ollama 재시작
brew services restart ollama

# 연결 테스트
curl http://localhost:11434
```

#### 번역이 느림
- 모델 전환 후 첫 번역은 더 오래 걸림 (모델 로딩)
- 더 빠른 응답을 원하면 qwen3:8b 사용 (더 작은 모델)
- 많이 사용하기 전에 Ollama 워밍업 확인

#### 모델을 찾을 수 없음
```bash
# 설치된 모델 확인
ollama list

# 누락된 모델 다운로드
ollama pull qwen3:8b
```

## 사용 예시

### VS Code에서 주석 작성
```
1. 코드에서 주석 위치에 커서
2. ⇧⌘,
3. "이 함수는 사용자 인증을 처리합니다"
4. ⇧⌘,
→ // 이 함수는 사용자 인증을 처리합니다
```

### Notes에서 긴 문장
```
1. ⇧⌘,
2. "오늘 할 일은 프로젝트 문서 작성하고, 팀 미팅 참석하고, 코드 리뷰 완료하기"
3. ⇧⌘,
→ 전체 문장 자동 입력!
```

## 문제 해결

### 이상한 텍스트가 나올 때 (예: "is a is is is")

음성 대신 무의미한 텍스트가 출력되면:

1. **마이크 권한 확인** (가장 흔한 원인)
   - 시스템 설정 → 개인 정보 보호 및 보안 → 마이크
   - **Python** 또는 **터미널** 활성화
   - 권한 부여 후 앱 재시작

2. **마이크 작동 확인**
   - 음성 메모 앱에서 녹음 테스트
   - 시스템 설정 → 사운드 → 입력에서 입력 레벨 확인

3. **로그 확인**
   ```bash
   tail -f /tmp/stt_whisper.log
   ```

### 설치 문제

#### `command not found: uv`
uv 패키지 매니저를 PATH에서 찾을 수 없습니다. 전체 경로로 실행:
```bash
$HOME/.local/bin/uv sync
```

또는 PATH에 추가:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

#### `fatal error: 'portaudio.h' file not found`
PortAudio 라이브러리가 없어 PyAudio 빌드 실패:
```bash
brew install portaudio
uv sync  # 재시도
```

### 성능 문제 (인텔 맥)

**참고**: 이 도구는 Apple Silicon Mac (M1/M2/M3/M4)에서 Metal GPU 가속으로 최적의 성능을 발휘합니다.

**인텔 맥**에서 전사가 느리다면:
- CPU 전용 처리로 느림 (Metal GPU 미지원)
- `small` 대신 `base` 모델 사용 권장 (더 빠름)
- 전사 시간이 1-2초 대신 5-10초 걸릴 수 있음

base 모델로 전환:
```bash
# 1. base 모델 다운로드
cd whisper.cpp
bash ./models/download-ggml-model.sh base

# 2. whisper_transcriber.py 27번째 줄 수정
# 변경: WHISPER_MODEL = WHISPER_CPP_DIR / "models" / "ggml-base.bin"
```

### 마이크 아이콘이 계속 켜져 있을 때

주황색 마이크가 녹음 중지 후에도 사라지지 않으면:

```bash
# 긴급 정지 스크립트 실행
./stop_all.sh
```

**원인**: 프로세스가 중복 실행되었거나 제대로 종료되지 않음
**해결**: 위 스크립트가 모든 프로세스를 정리하고 마이크 아이콘이 사라집니다

수동으로 확인하려면:
```bash
# 실행 중인 프로세스 확인
ps aux | grep main_whisper

# 수동 종료
pkill -9 -f main_whisper.py
rm -f /tmp/stt_whisper.pid
```

### 붙여넣기가 안 될 때
→ 시스템 설정 → 개인 정보 보호 및 보안 → 손쉬운 사용
→ **Hammerspoon** 활성화

### 전사 정확도가 낮을 때
→ 조용한 환경에서 마이크에 가까이 말하기
→ 마이크 권한 확인 (위 참조)
→ 또는 더 큰 모델 사용 (small, medium)

### Hammerspoon이 실행되지 않을 때
```bash
# 수동 실행
open -a Hammerspoon

# 설치 확인
ls -la /Applications/Hammerspoon.app
```

### 로그 확인
```bash
# 메인 로그
tail -f /tmp/stt_whisper.log

# 토글 디버그 로그
tail -f /tmp/stt_whisper_toggle_debug.log
```

## 모델 비교

| 모델 | 크기 | 속도 | 정확도 | 추천 |
|------|------|------|--------|------|
| base | 141MB | 빠름 | 보통 | 빠른 응답 필요 시 |
| **small** | **466MB** | **중간** | **우수** | **현재 사용 중** |
| medium | 1.5GB | 느림 | 최고 | 최고 정확도 |

### 모델 변경하기

다른 모델로 바꾸려면:
```bash
# 1. 모델 다운로드
cd whisper.cpp
bash ./models/download-ggml-model.sh medium  # 또는 base, large

# 2. whisper_transcriber.py 수정
# WHISPER_MODEL = WHISPER_CPP_DIR / "models" / "ggml-medium.bin"
```

## 핵심 기술

1. **Whisper.cpp** - OpenAI Whisper의 C++ 포팅
   - Metal GPU 가속 (M1/M2/M3/M4 자동 인식)
   - CPU만 사용 대비 3-4배 빠름
2. **Hammerspoon** - macOS 자동화, 전역 단축키
3. **pynput** - Python 키보드 제어, 자동 붙여넣기
4. **VAD (Voice Activity Detection)** - 음성 자동 감지

## GPU 가속 확인

실행 로그에서 확인 가능:
```bash
tail -f /tmp/stt_whisper.log | grep -i "gpu\|metal"
```

성공적으로 GPU 사용 중이면:
```
use gpu    = 1
GPU name:   Apple M3 Max
ggml_metal_device_init: ...
```

## 라이선스

MIT License

## 기반 프로젝트 및 참고

### 기반 프로젝트
- [**vertuzz/stt-typer**](https://github.com/vertuzz/stt-typer) - 원본 프로젝트 (Google Gemini API 기반)
- [**whisper.cpp**](https://github.com/ggml-org/whisper.cpp) - OpenAI Whisper의 C++ 포팅 (로컬 실행)

### 사용 도구
- [Hammerspoon](https://www.hammerspoon.org/) - macOS 자동화 및 전역 단축키
- [pynput](https://pypi.org/project/pynput/) - Python 키보드 제어

