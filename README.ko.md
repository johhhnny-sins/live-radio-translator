# Live Radio Translator: 외국 라디오를 PC에서 실시간 텍스트로, Claude용 MCP 서버 포함

![Live Radio Translator 글자 앞에 놓인 휴대용 트랜지스터 라디오](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

Live Radio Translator는 인터넷 라디오를 듣고, 사용자의 컴퓨터에서 Whisper로 말을 글로 옮깁니다. 영어 번역은 자체적으로 할 수 있습니다. Claude와 함께 쓰면 지난 몇 분 동안 무슨 이야기가 나왔는지 자신의 언어로 물어볼 수 있습니다.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **실시간 라디오용**: 스트림 주소만 넣으면 시작합니다
- **Claude에게 질문 가능**: 커넥터로 방금 몇 분 동안 나온 내용을 물어볼 수 있습니다
- **내 PC에서 처리**: 음성을 로컬에서 글로 바꾸며 소리는 저장하지 않습니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 음성 인식은 틀릴 때가 있습니다. 특히 이름, 숫자, 배경 음악이 있을 때 그렇습니다. 긴급하거나 공식적인 정보를 확인하는 용도로 쓰지 마세요.

![데모: Live Radio Translator](images/demo.gif)

## 테스트한 환경

| 환경 | 결과 |
| --- | --- |
| 프랑스어 뉴스 방송, `small` 모델, CPU만 사용 | 프랑스어 텍스트와 쓸 만한 영어 번역을 얻음 |
| MCP 서버, 테스트용 클라이언트 | 받아쓴 내용을 정상적으로 반환함 |
| Claude Desktop, 사운드 카드 오디오 입력, 다른 언어 | 테스트하지 않음 |

## 하는 일

- mp3, aac, m3u8 스트림에 연결하고 끊기면 다시 연결합니다.
- 언어를 자동으로 감지하거나 `--language`로 지정한 언어를 사용합니다.
- 15초마다 시각과 함께 텍스트를 표시합니다.
- 지난 몇 분의 텍스트를 돌려주는 도구 `radio_transcript`를 Claude에 제공합니다.

## 필요한 것

| 항목 | 필수 여부 | 구하는 방법 |
| --- | --- | --- |
| Windows, macOS, Linux | 필수 | Windows 11에서 테스트함 |
| uv | 필수 | `winget install astral-sh.uv`. Python과 필요한 패키지도 함께 준비합니다. |
| Git | 필수 | `winget install Git.Git` |
| Whisper 모델 | 필수 | 처음 실행할 때 내려받으며 `small`은 약 0.5GB |
| 인터넷 연결 | 필수 | 라디오 수신용 |
| Claude Code 또는 Claude Desktop | 선택 | 질문하거나 다른 언어로 번역할 때 |

## 빠른 시작

![세 단계: 스트림, 듣기, 번역](images/steps.png)

1. 위 명령으로 uv를 설치하고 새 터미널을 엽니다.
2. 웹페이지가 아니라 **스트림** 주소를 찾습니다. 보통 `.mp3`, `.aac`, `.m3u8`로 끝납니다.
3. 아래 첫 번째 명령을 실행하고 모델이 내려받아질 때까지 기다립니다.
4. 영어로 보려면 `--english`를 붙입니다. 다른 언어로 보려면 마지막 명령으로 Claude Code에 연결한 뒤 “지난 10분 동안 라디오에서 무슨 이야기를 했어?”라고 물어보세요.

## 데이터를 보호하는 방법

- 소리는 사용자의 컴퓨터에서 처리되며 저장되지 않습니다.
- 텍스트는 메모리에만 있고 프로그램을 닫으면 사라집니다.
- Claude를 쓰면 Claude가 요청한 텍스트가 Claude로 전송됩니다.
- 사용이 허용된 방송과 오디오만 듣고, 그 내용을 다시 게시하지 마세요.

## 명령줄

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

모델은 빠른 것부터 정확한 것 순으로 `tiny`, `base`, `small`, `medium`, `large-v3`입니다. 텍스트는 최소 15초 늦게 나옵니다.

## Claude Code, Codex 등 AI 명령줄 도구와 함께 사용

[`AGENTS.md`](AGENTS.md)에 AI가 안전하게 작업하는 방법이 적혀 있습니다. 복제한 폴더에서 도구를 열고 다음을 붙여 넣으세요.

> AGENTS.md를 읽고 이 주소의 라디오를 켠 다음, 처음 몇 줄이 나오면 무슨 이야기를 하는지 내 언어로 알려 줘:

## 다른 도구와 비교

| 도구 | Windows에서 필요한 공간 |
|---|---|
| **Live Radio Translator** | **약 0.8 GB, 패키지와 모델 포함** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | 다운로드 2.7 GB, 모델 별도 |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | 다운로드 100 MB, OBS 별도 |

2026년 12월 30일에 확인했습니다. Buzz는 창이 있고 파일과 마이크도 처리합니다. LocalVocal은 OBS 자막용입니다. 이 도구는 실시간 라디오용이며 Claude에 연결할 수 있습니다.

라디오 방송에서 첫 텍스트를 얻기까지 여기서는 6단계, Buzz에서는 11~14단계입니다(두 공식 안내서 기준).

## 자주 묻는 질문

**라디오를 따라가지 못합니다.** 더 작은 모델을 쓰세요: `--model base`.

**텍스트가 틀립니다.** `--language`로 언어를 지정하고 `--model medium`을 써 보세요.

**제 언어로 번역할 수 있나요?** Whisper는 영어로만 번역합니다. 다른 언어로는 Claude가 번역할 수 있습니다.

**그래픽 카드가 필요한가요?** 아니요, CPU로 실행됩니다.

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

스트림 주소, 언어, 표시된 메시지를 [issue](../../issues)로 알려 주세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 비상업적 사용은 무료입니다. 상업적으로 사용하려면 먼저 [issue](../../issues)로 문의해 주세요. OpenAI, Anthropic, RFI와(과) 관련 없는 독립 프로젝트입니다. 사용에 따른 책임은 사용자에게 있습니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
