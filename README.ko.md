<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/logo.svg" width="112" alt="VoxWeave">
</p>

<h1 align="center">VoxWeave</h1>

<p align="center">
  <strong>Windows PC에서 RVC로 미디어 파일의 음성을 오프라인 변환하고 마이크 소리를 실시간으로 바꿉니다.</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <strong>한국어</strong> | <a href="./docs/ARCHITECTURE.md">문서</a> | <a href="./CONTRIBUTING.md">기여</a> | <a href="https://github.com/CheshireMew/VoxWeave/issues">피드백</a>
</p>

<p align="center">
  <a href="https://x.com/0xCheshire" title="X"><img src="https://img.shields.io/badge/X-%400xCheshire-000000?logo=x&amp;logoColor=white" alt="X：@0xCheshire"></a>
  <a href="https://t.me/CheshireBTC" title="Telegram"><img src="https://img.shields.io/badge/Telegram-CheshireBTC-26A5E4?logo=telegram&amp;logoColor=white" alt="Telegram：CheshireBTC"></a>
  <a href="https://blog.blacknico.com/" title="Blog"><img src="https://img.shields.io/badge/Blog-blog.blacknico.com-2E7D32?logo=rss&amp;logoColor=white" alt="블로그：blog.blacknico.com"></a>
  <a href="https://blacknico.com/" title="Homepage"><img src="https://img.shields.io/badge/Home-blacknico.com-1F6FEB?logo=googlechrome&amp;logoColor=white" alt="홈페이지：blacknico.com"></a>
</p>

<p align="center">
  <a href="https://github.com/CheshireMew/VoxWeave/stargazers"><img src="https://img.shields.io/github/stars/CheshireMew/VoxWeave?style=flat" alt="GitHub Stars"></a>
  <a href="https://github.com/CheshireMew/VoxWeave/forks"><img src="https://img.shields.io/github/forks/CheshireMew/VoxWeave?style=flat" alt="GitHub Forks"></a>
  <a href="https://github.com/CheshireMew/VoxWeave/blob/main/LICENSE"><img src="https://img.shields.io/github/license/CheshireMew/VoxWeave?style=flat" alt="Repository License"></a>
</p>

<!-- readme-header:end -->

VoxWeave는 Windows PC에서 실행하는 RVC 음성 변환 워크스테이션입니다. 오디오, 노래, 영상, 폴더나 마이크 입력을 받아 데스크톱에서 미리 듣기, 오프라인 변환, 실시간 음성 변환과 일괄 처리를 할 수 있습니다. 작업 센터에서 결과, 실패 원인과 파일 위치를 확인하세요.

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="하나의 로컬 서비스가 미디어, 폴더와 마이크 입력을 받아 검증 정보를 포함한 파일을 만들거나 변환한 소리를 실시간으로 재생합니다.">
</p>

## 용도별 기능과 시작 위치

| 하려는 일 | 제공 기능 | 시작 위치 |
| --- | --- | --- |
| 음성, 노래 또는 영상 변환 | 이전 상태로 되돌릴 수 있는 변환 프로젝트, 구간별 다중 음색 타임라인, 후처리 체인과 결과 버전 | 변환 프로젝트 |
| 실시간 마이크 음성 변환 | 재사용 가능한 장면, 가상 사운드 카드 라우팅, 전역 제어, 원음과 처리음을 분리한 2트랙 녹음 | 실시간 음성 변환 |
| 폴더 전체 처리 또는 새 파일 자동 수신 | 사전 검사, 이름 템플릿, 필터와 충돌 정책을 지원하고 중단 후 재개할 수 있는 공유 작업 | 일괄 처리 및 모니터링 |
| 스크립트 또는 외부 에이전트 연동 | 실행 중인 서비스에서 조회할 수 있는 로컬 HTTP/WebSocket, CLI 및 stdio MCP 인터페이스 | CLI, API 및 MCP |

실제 기기에서 검증한 환경은 Windows 11과 NVIDIA CUDA입니다. 소스 코드에는 Linux와 macOS용 처리도 남아 있지만 두 플랫폼 모두 실기기 검증을 마치지 않았습니다. EXE에 대용량 런타임이나 음성 모델은 포함되지 않습니다. 처음 사용할 때 화면에서 필요한 런타임 구성 요소와 추천 모델을 내려받을 수 있으며 해시로 무결성을 확인합니다. 가상 사운드 카드, 모델 학습, GPT-SoVITS는 제공하지 않습니다.

## 빠른 시작

### 1. EXE 사용

`VoxWeave.exe`를 두 번 클릭하면 기존 VoxWeave 데이터, RVC 환경과 FFmpeg를 먼저 찾습니다. 기존 환경이 있으면 재사용하고, 없으면 시스템 드라이브를 제외하고 여유 공간이 충분한 드라이브를 골라 `VoxWeave` 데이터 폴더를 만듭니다. 적합한 드라이브를 찾을 수 없을 때만 직접 선택해야 합니다. EXE 폴더에는 데이터 폴더의 위치와 런타임 검사 결과를 저장합니다. 용량이 큰 런타임, 모델, 캐시, 로그와 작업 결과물은 데이터 폴더에 저장합니다. NVIDIA 환경에서 처음 전체 설치할 때는 12GiB 이상의 여유 공간이 필요합니다.

프로그램은 감지한 실행 환경을 자동 검사합니다. 구성이 완전하면 바로 사용하고 FFmpeg만 없으면 ‘누락된 구성 요소 설치’로 FFmpeg만 보충합니다. 기존 RVC가 자가 진단을 통과하지 못하면 설치 항목, 저장 위치와 필요 용량을 알려 주고 사용자가 확인한 뒤에만 지정 버전의 Python 3.12, RVC와 FFmpeg를 다운로드합니다. 모델 라이브러리가 비어 있으면 기존 RVC의 `assets\weights`와 인덱스 폴더를 자동으로 검색합니다. 그래도 모델이 없으면 입문용 음색 두 가지(청년 남성, 선배 여성)를 받을지 묻습니다. 취소하면 다운로드 작업이 생기지 않습니다. 다른 중국어 음색은 라이브러리에서 개별 선택할 수 있습니다.

### 2. 소스 코드로 실행

개발에는 Python 3.12와 Git이 필요합니다. 데이터 폴더는 소스 폴더 밖에 두어야 합니다. Python 환경, pip 캐시, 임시 파일, 데이터베이스, 로그, 다운로드와 작업 결과물이 모두 이곳에 저장됩니다.

```powershell
git clone https://github.com/CheshireMew/VoxWeave.git
cd VoxWeave
.\scripts\bootstrap.ps1 -DataRoot D:\Tools\VoxWeave
```

호환되는 지정 버전의 RVC 환경이 이미 있다면 처음 설정할 때 함께 지정할 수 있습니다.

```powershell
.\scripts\bootstrap.ps1 `
  -DataRoot D:\Tools\VoxWeave `
  -RvcRoot E:\path\to\Retrieval-based-Voice-Conversion-WebUI `
  -RvcPython E:\path\to\Retrieval-based-Voice-Conversion-WebUI\.venv\Scripts\python.exe `
  -Ffmpeg D:\path\to\ffmpeg.exe `
  -Ffprobe D:\path\to\ffprobe.exe
```

`requirements.lock`에는 Windows와 Python 3.12에서 검증한 의존성이 기록돼 있습니다. 최초 설정과 CI는 같은 제약 파일을 사용합니다. 소스 폴더에는 데이터 경로를 가리키는 `.voxweave.local.json`만 남으며 Git에서 무시됩니다.

### 3. 소스에서 데스크톱 앱 시작

저장소 루트에서 `VoxWeave.vbs`를 두 번 클릭하면 콘솔 창 없이 시작합니다. 시작 오류를 확인하려면 PowerShell에서 다음 명령을 실행하세요.

```powershell
.\scripts\run.ps1
```

`VoxWeave.bat`는 이전 바로 가기에서 받은 호출을 `VoxWeave.vbs`로 넘기고 즉시 종료합니다. 소스 업데이트 후에는 `.\scripts\voxweave.ps1 service stop`으로 기존 서비스를 정상 종료한 뒤 앱을 다시 시작하세요.

### 4. RVC 환경이 없을 때 런타임 설치

먼저 데스크톱 앱을 열어 로컬 서비스를 실행한 다음 새 PowerShell 창에서 설치 작업을 요청하세요.

```powershell
.\scripts\voxweave.ps1 --json execute runtime.install --arguments '{}'
```

설치 작업은 지정 버전의 Python, RVC 소스, FFmpeg와 필수 추론 리소스를 데이터 폴더에 넣습니다. VoxWeave에서 실제로 사용하는 추론, 실시간 오디오, 모델 검사와 음성 분석 의존성만 설치합니다. RVC 웹 UI, 학습 패널, Gradio, TensorBoard는 설치하지 않습니다. 라이선스를 확인할 수 없는 보컬 분리 가중치는 기본적으로 다운로드하지 않습니다. WeSpeaker ONNX 가중치는 CC-BY-4.0에 따라 설치됩니다. 자세한 범위는 [외부 구성 요소 안내](THIRD_PARTY_NOTICES.md)를 참조하세요.

### 5. 첫 변환 완료하기

1. ‘모델 라이브러리’에서 추천 모델을 내려받거나 로컬 폴더를 검색하거나, 사용 권한이 있는 `.pth`와 선택 사항인 `.index`를 추가하세요.
2. ‘변환 작업대’에서 입력 파일, 출력 위치와 대상 모델을 선택하세요.
3. 먼저 미리 듣기를 생성하고 피치, F0, 인덱스 비율 등을 확인한 후 전체 변환을 시작하세요.
4. ‘작업 센터’에서 진행 상황을 확인하고 완료 후 최종 파일을 재생하거나 열어 보세요.

앱은 로컬 서비스를 직접 시작했는지 기억합니다. 창을 닫으면 해당 창에서 시작한 서비스만 중지하고 GPU를 반환합니다. CLI나 다른 도구가 독립적으로 시작한 서비스는 그대로 둡니다. 설정에서도 ‘서비스 중지, GPU 해제 후 종료’를 선택할 수 있습니다.

VoxWeave는 기본적으로 기존 결과를 덮어쓰지 않습니다. 작업을 제출할 때 입력 파일, 모델과 인덱스의 식별 정보를 고정하고 실행 전후에 다시 확인합니다. 결과 목록에는 최종 파일과 SHA-256을 기록해 재시도 도중 변경된 소스나 모델이 모르게 사용되는 일을 방지합니다.

## 세 가지 주요 작업 흐름

### 오프라인 미디어

변환 작업대는 WAV, FLAC, MP3, MP4와 MKV를 지원합니다. 음성 모드에서는 화자를 먼저 분석하고 선택한 사람의 목소리만 변환할 수 있습니다. 프로젝트에 파형과 구간 경계, 구간별 활성화 여부, 음색과 매개변수가 저장됩니다. 구간 분할과 병합, 실행 취소와 다시 실행, 이전 버전 복원을 지원합니다. 한 프로젝트에서 구간마다 다른 모델을 지정할 수 있으며 렌더링할 때는 같은 모델의 구간을 모아 불러온 모델을 재사용합니다. 노래 모드에서는 사용자가 분리 모델을 준비하면 보컬을 처리한 후 반주와 다시 믹싱할 수 있습니다. 최대 네 가지 설정으로 재생 위치가 동기화된 A/B 미리 듣기를 만들 수 있고, 모델 라이브러리에서는 같은 소스와 설정으로 음색 2~8개를 비교할 수 있습니다.

프리셋은 복사, 수정, 보관, 복원, 가져오기와 내보내기를 지원합니다. 모델 라이브러리에서 표지, 이름, 태그, 즐겨찾기, 메모, 미리 듣기 샘플을 관리하고 사용 횟수, 마지막 사용 시각, 중복 가중치와 무결성 검사 결과를 확인할 수 있습니다. 후처리에는 잔향 제거, 잡음 제거, 로우컷, 저역과 명료도 EQ, 압축, 치찰음 제어, 목표 음량 설정, 리미팅, 앞뒤 무음 처리가 포함됩니다. 긴 오디오는 에너지가 낮은 지점에서 나누지만 RVC 모델은 한 번만 불러옵니다. 영상은 원본 영상 스트림과 오디오 트랙을 복사한 뒤 이름이 붙은 변환 음성 트랙을 추가합니다. 최종 출력 전에 디코딩, 파일 목록과 해시를 확인합니다. 결과마다 상위·하위 관계가 있는 버전 기록이 남아 설정과 출력 차이를 확인하고 A/B 재생을 하거나 당시의 입력 및 모델 버전으로 정확히 다시 실행할 수 있습니다.

### 실시간 마이크

‘설정 및 진단’에서 Windows 오디오 인터페이스, 마이크와 재생 장치를 지정한 다음 ‘실시간 음성 변환’에서 모델과 매개변수를 선택하세요. 입력과 출력은 같은 오디오 인터페이스를 사용해야 합니다. 연속 모드에서는 재생음이 마이크에 다시 들어가지 않도록 헤드폰을 권장합니다.

실시간 화면에서는 지연 시간을 0.25초, 0.5초, 1.0초 중에서 선택합니다. 마이크 보정은 바닥 잡음, 신호 대 잡음비, 음역과 장치 안정성을 측정하고 노이즈 게이트, VAD 임계값, 피치, 인덱스 비율과 지연 단계의 권장값을 제시합니다. 라우팅 테스트는 지정된 입출력 장치를 실제로 열어 신호가 돌아오는지 확인합니다. Silero VAD와 사용자가 정한 마이크 활성화 임계값을 함께 사용해 추론 시작 시점을 정합니다. 테스트 모드는 한 문장을 통째로 녹음하고 변환한 뒤 말이 끊기면 재생하므로 연속 모니터링 전에 효과를 확인하기 좋습니다. 장면은 장치 이름을 기준으로 모델, 라우팅, 매개변수, 녹음 여부와 단축키를 저장합니다. 재시작 후 장치 번호가 바뀌어도 다시 연결합니다.

연속 세션에서는 모델을 재시작하지 않고 원음 바이패스, 음소거, 녹음, 눌러서 말하기를 즉시 전환할 수 있습니다. 기본 창을 숨겨도 플로팅 미니 패널과 시스템 트레이에서 조작할 수 있습니다. 기본 전역 단축키 `Ctrl+Alt+F9/F10/F11/F12`는 각각 시작·중지, 바이패스, 음소거, 눌러서 말하기에 대응합니다. 녹음은 데이터 폴더의 `artifacts/realtime`에 마이크 원음과 최종 처리음 WAV로 나누어 저장하며 파일 해시, 모델 버전, 실행 지표가 담긴 목록도 함께 기록합니다. 중지 후 원음과 당시 모델 설정을 곧바로 오프라인 변환 프로젝트로 전환할 수 있습니다. 라우팅 도우미는 VB-CABLE과 Voicemeeter를 인식합니다.

실시간 세션과 오프라인 작업은 GPU를 공유합니다. 오프라인 작업 실행 중에는 실시간 세션을 시작할 수 없으며, 실시간 세션을 시작한 뒤 들어온 작업은 대기하다가 세션 종료 후 실행됩니다. 모델 예열 중에는 오프라인 작업이 멈추므로 백그라운드에서 자동 예열하지 않습니다. ‘모델 준비’를 누르거나 바로 실시간 세션을 시작해 예열이 끝날 때까지 기다릴 수 있습니다. 활성 세션 없이 실시간 화면을 벗어나면 상주 워커와 GPU 메모리를 해제합니다.

### 일괄 처리 및 상시 모니터링

일괄 처리 규칙에는 입력·출력 폴더, 여러 모델과 프리셋 조합, 모니터링 상태를 데이터베이스에 저장합니다. 각 조합마다 확장자와 포함·제외 glob을 따로 지정해 한 입력에서 여러 모델의 결과를 한꺼번에 얻을 수 있습니다. 이름 템플릿에 `{variant}`가 없어도 조합별 경로가 구분됩니다. 규칙을 수정하거나 보관하고 복원할 수 있으며 보관해도 규칙, 작업과 파일은 삭제되지 않습니다. 실행 전 파일 수, 결과 수, 용량, 대상 경로와 충돌 여부를 검사할 수 있습니다. 이름 템플릿은 `{stem}`, `{source_ext}`, `{variant}`, `{model}`, `{preset}`, `{hash}`를 지원합니다. 폴더 구조 유지 여부, 출력 형식과 충돌 시 건너뛰기, 새 버전 생성 또는 덮어쓰기를 선택하세요. 새 파일은 쓰기가 안정된 후 대기열에 들어갑니다. 입력 목록에서 출력 폴더를 제외하고 내용의 SHA-256으로 중복을 제거합니다. 실패한 항목만 모델, 프리셋과 출력 경로를 바꿔 다시 시도할 수 있습니다.

작업 센터에서 모든 작업을 조회하고 취소하거나 재시도할 수 있습니다. 설정 화면은 결과, 중간 파일, 실패한 실행, 모델, 캐시와 구성 요소별 디스크 사용량을 표시합니다. 보관한 작업은 검증 후 복원할 수 있습니다. 데이터 폴더를 이전할 때는 먼저 요약이 담긴 계획을 만들고, 서비스를 종료한 뒤 복사하고 파일별로 확인한 후 경로를 전환해 다시 시작합니다. 이전 폴더는 복구용으로 유지합니다. VoxWeave는 중간 파일을 자동으로 삭제하지 않습니다. 업데이트 화면은 프로젝트의 GitHub Releases만 조회합니다. Windows ZIP은 게시자가 SHA-256 값을 제공한 경우에만 내려받을 수 있습니다. 새 버전을 기존 버전과 나란히 설치하고, 활성화 후 기한 내 정상 상태를 보고하지 않으면 실행기가 이전 버전으로 자동 복귀합니다.

## CLI, 로컬 API 및 MCP

데스크톱 앱, CLI와 자동화 도구는 모두 같은 로컬 서비스의 클라이언트입니다. 호출 전 실행 중인 서비스가 제공하는 작업과 스키마를 조회하세요. 오래된 규격을 스크립트에 고정하지 마세요.

```powershell
.\scripts\voxweave.ps1 --json describe
.\scripts\voxweave.ps1 --json models
.\scripts\voxweave.ps1 --json execute runtime.inspect --arguments '{}'
```

모든 요청은 `voxweave-control v1`을 사용합니다. 상태를 변경하는 작업과 장시간 작업에는 전역에서 고유한 `request_id`가 필요합니다. 네트워크가 끊긴 후 같은 ID, 작업, 매개변수와 호출자 정보로 재전송하면 중복 실행 없이 최초 호출 결과를 돌려줍니다. 장시간 작업은 즉시 `task_id`를 반환합니다. 이후 `task get`으로 조회하거나 서비스 검색 파일에 명시된 인증된 로컬 WebSocket에 연결하세요.

```powershell
.\scripts\voxweave.ps1 --json execute conversion.run --arguments '{
  "input":"D:\\media\\source.wav",
  "output":"D:\\media\\source-converted.wav",
  "model":"MODEL_ID_FROM_MODELS",
  "pitch":9,
  "f0":"rmvpe",
  "content_mode":"clean",
  "overwrite":false
}'

.\scripts\voxweave.ps1 --json task get TASK_ID
```

서비스는 `127.0.0.1`의 임의 포트에서만 수신합니다. 서비스 검색 파일에는 PID, 프로토콜 버전과 임시 토큰이 들어 있습니다. 클라이언트는 프로세스와 핸드셰이크를 먼저 검증해 오래된 파일을 재사용하지 않습니다. 전체 요청, 작업 및 WebSocket 규격은 [프로토콜 안내](docs/PROTOCOL.md)를 참조하세요.

외부 에이전트는 stdio MCP 서버를 직접 시작할 수도 있습니다. VoxWeave 안에 채팅 UI나 모델 런타임을 추가할 필요가 없습니다.

```powershell
python -m voxweave.mcp_server
```

MCP 서버는 실행 중인 로컬 서비스에서 최신 `describe` 명세를 읽어 각 공개 작업을 `voxweave_<작업명>` 도구로 동적 노출합니다. 장시간 작업은 영구 저장된 `task_id`를 반환하며 에이전트는 이후 `voxweave_task_get`을 호출해 결과를 확인합니다. 클라이언트 설정과 호출 제약은 [외부 에이전트와 MCP](docs/MCP.md)를 참조하세요.

## 데이터, 모델 및 사용 범위

- 프로젝트와 변경 이력, 결과 버전, 모델, 프리셋, 작업, 일괄 처리 규칙, 실시간 세션과 장면, 이벤트, 결과물과 보관 기록의 상태는 SQLite를 유일한 기준으로 삼습니다.
- 구조화된 JSON 로그는 데이터 폴더의 `logs`에 기록합니다. 파일당 10MB이며 순환 파일을 최대 5개 유지합니다.
- 진단 내보내기에는 런타임, 모델, 작업, 실시간 세션, 저장소 통계와 로그 목록이 포함됩니다. 모델이나 미디어 자체는 포함하지 않습니다.
- 외부 모델은 원래 경로로 등록합니다. VoxWeave는 가중치와 인덱스 해시를 계산하며 모델을 복사하거나 이름을 바꾸거나 업로드하지 않습니다.
- URL로 등록하는 모델에는 출처, 최종 크기와 SHA-256이 필요합니다. 원본 배포처에 명확한 라이선스가 없으면 ‘사용 허가 미명시’로 표시하며 사용이 승인된 것으로 간주하지 않습니다.

음성 모델은 실제 인물이나 캐릭터의 목소리를 모방할 수 있습니다. 사용자는 목소리의 당사자, 모델 제작자와 자료 권리자로부터 필요한 허가를 받고 관련 법률과 플랫폼 규칙을 준수해야 합니다. [모델 출처 및 사용 허가 정책](MODEL_POLICY.md)을 참조하세요.

## 아키텍처 및 검증

QML 데스크톱 앱, CLI와 외부 도구는 인증된 루프백 API로만 백엔드 서비스에 접근하며 모델 검색, 작업 데이터베이스 수정이나 RVC 호출을 직접 수행하지 않습니다. 오프라인 작업은 워커 스레드 하나가 순차 처리하고, 실시간 세션은 독립된 상주 프로세스를 사용합니다. 두 작업은 하나의 GPU 스케줄러가 조정합니다.

관련 문서

- [아키텍처와 데이터 관리 범위](docs/ARCHITECTURE.md)
- [프로토콜 안내](docs/PROTOCOL.md)
- [외부 에이전트와 MCP](docs/MCP.md)
- [Windows 0.1 실기기 검증 기록](docs/VALIDATION.md)
- [공개 스키마](schemas/)
- [변경 이력](CHANGELOG.md)

## 개발

빠른 시작을 따라 소스 개발 환경을 만든 후 현재 Windows 검증 명령을 실행하세요.

```powershell
D:\Tools\VoxWeave\.venv\Scripts\python.exe -m ruff check .
D:\Tools\VoxWeave\.venv\Scripts\python.exe -m pytest
```

실제 CUDA 실행 경로를 검증하는 스크립트는 실행 중인 서비스를 통해 모델 확인부터 작업 제출, RVC 추론, 최종 미디어 디코딩까지 진행합니다.

```powershell
D:\Tools\VoxWeave\.venv\Scripts\python.exe scripts\verify_real_user_chain.py `
  --input D:\media\voice.wav `
  --model MODEL_ID_FROM_MODELS `
  --output-root D:\Tools\VoxWeave\validation\run
```

기여하기 전에 [CONTRIBUTING.md](CONTRIBUTING.md)를 읽어 주세요. 현재 검증 대상은 Windows뿐입니다. 정식 배포물은 설치가 필요 없는 Windows x64 ZIP입니다. 일반 기여 과정에서는 배포 파일을 만들지 않습니다.

유지 관리자는 작업 트리가 깨끗한 커밋에서만 정식 배포물을 빌드할 수 있습니다. 출력 폴더는 저장소와 시스템 드라이브 밖에 있어야 합니다.

```powershell
.\scripts\build-exe.ps1 `
  -Python D:\Tools\VoxWeave\.venv\Scripts\python.exe `
  -OutputRoot D:\Tools\VoxWeave\release-builds
```

같은 버전과 커밋 조합에는 빌드 폴더 하나만 유지할 수 있습니다. 이 명령은 ZIP, SHA-256, 파일 목록과 릴리스 요약을 생성합니다. ZIP을 별도 폴더에 풀어 파일마다 다시 검증하고 화면에 표시하지 않고 실행해 봅니다. 버전, 커밋, 구성 요소 라이선스, 런타임 DLL, QML 시작 또는 파일 해시 중 하나라도 일치하지 않으면 실패합니다. 자세한 제약은 [Windows 릴리스 절차](docs/RELEASING.md)를 참조하세요.

## Star History

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/CheshireMew/VoxWeave/star-history/star-history-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/CheshireMew/VoxWeave/star-history/star-history.svg">
  <img alt="VoxWeave GitHub Star History" src="https://raw.githubusercontent.com/CheshireMew/VoxWeave/star-history/star-history.svg">
</picture>

GitHub Actions가 차트를 정기적으로 생성해 별도의 `star-history` 브랜치에 게시합니다.

## 라이선스 및 외부 구성 요소

VoxWeave 소스 코드는 [AGPL-3.0-or-later](LICENSE-NOTICE.md)를 따릅니다. 전체 라이선스 안내는 [LICENSING.md](LICENSING.md)에 있습니다. Windows ZIP에는 데스크톱 앱 실행에 필요한 CPython, PySide6/Qt와 Python 의존성이 포함됩니다. RVC, 관리형 RVC Python 환경, FFmpeg, 추론 가중치와 음성 모델은 포함되지 않습니다. 모든 ZIP에 전체 라이선스 폴더, Qt/PySide 소스 및 교체 안내와 파일별 해시 목록을 넣습니다. 정확한 출처, 고정 버전과 재배포 범위는 [외부 구성 요소 안내](THIRD_PARTY_NOTICES.md)를 참조하세요.
