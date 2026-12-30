# RAW Cleanup: JPG가 없는 RAW 사진 찾기, JPG 이름이 바뀌어도 가능

![RAW Cleanup 글자 앞에 놓인 사진 필름](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

RAW Cleanup은 JPG로 한 번도 내보내지 않은 RAW 파일을 찾아 별도 폴더로 옮깁니다. 확인한 뒤 공간을 비울 수 있습니다. 카메라 모델과 촬영 시각으로 사진을 맞추므로 Lightroom에서 JPG 이름을 바꿨어도 작동합니다. 아무것도 지우지 않습니다.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Windows용 다운로드 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **이름을 바꾼 사진도 찾음**: 파일 이름뿐 아니라 카메라와 촬영 시각을 비교합니다
- **신중함**: 확실하지 않으면 RAW를 남겨 둡니다
- **무료, 되돌리기 가능**: 파일을 지우지 않고 옮기기만 하며, 명령 하나로 되돌립니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 지우기 전에 옮겨진 파일을 살펴보세요. JPG가 없는 RAW도 남기고 싶은 사진일 수 있습니다.

![데모: RAW Cleanup](images/demo.gif)

## 테스트한 환경

| 환경 | 결과 |
| --- | --- |
| 행사 한 건, Nikon NEF 832개와 이름을 바꾼 JPG 288개 | 시뮬레이션에서 내보낸 파일 285개, 내보내지 않은 파일 547개(16.6GB)를 찾음 |
| 같은 행사의 NEF 21개 복사본으로 이동과 되돌리기 | 15개를 XMP 파일과 함께 옮긴 뒤 모두 원래와 똑같이 되돌림 |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF 등 다른 형식 | 확장자로 인식하며 실제 사진으로는 테스트하지 않음 |

## 하는 일

- 모든 RAW와 JPG에서 카메라 모델과 1초 미만까지의 촬영 시각을 읽습니다.
- 카메라와 시각이 같거나 이름이 같은 JPG가 있으면 그 RAW를 남깁니다.
- 확실하지 않으면 RAW를 남깁니다. 예를 들어 연사 사진인데 JPG에 1초 미만의 시각이 없는 경우입니다.
- XMP 파일을 해당 RAW와 함께 옮깁니다.

## 필요한 것

| 항목 | 필수 여부 | 구하는 방법 |
| --- | --- | --- |
| Windows 10 / 11 | 필수 | Windows 11에서 테스트함 |
| ExifTool | 필수 | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | 아니요 | 코드를 직접 실행할 때만 Python 3.11 이상이 필요합니다. ZIP 버전에는 필요 없습니다. |

## 빠른 시작

![네 단계: 선택, 시뮬레이션, 이동, 되돌리기](images/steps.png)

1. 위 명령으로 ExifTool을 설치합니다.
2. ZIP을 내려받아 압축을 풀고 **raw_cleanup.exe**를 엽니다.
3. RAW 폴더를 끌어다 놓고, 이어서 내보낸 JPG 폴더를 끌어다 놓습니다.
4. 집계 결과를 확인하고 `YES`를 입력하면 파일을 옮깁니다.
5. `_not_exported` 폴더를 확인하고, 확실할 때 직접 지우세요.

## 데이터를 보호하는 방법

- 파일은 같은 드라이브의 `<폴더>_not_exported`로 옮겨집니다. `--undo`로 되돌립니다.
- JPG가 없거나, 일치하는 것이 하나도 없거나, 날짜도 맞는 이름도 없는 JPG가 있으면 멈춥니다.
- 파일을 덮어쓰지 않습니다.
- 아무것도 업로드하지 않습니다.

## 명령줄

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

`--jpg`는 여러 번 쓸 수 있습니다. 예를 들어 앨범용과 소셜 미디어용 내보내기 폴더를 함께 지정할 수 있습니다.

## Claude Code, Codex 등 AI 명령줄 도구와 함께 사용

[`AGENTS.md`](AGENTS.md)에 AI가 안전하게 작업하는 방법이 적혀 있습니다. 복제한 폴더에서 도구를 열고 다음을 붙여 넣으세요.

> AGENTS.md를 읽고 시뮬레이션을 실행한 뒤 결과를 설명해 줘. 무엇이든 바꾸기 전에 먼저 나에게 물어봐.

## 다른 도구와 비교

| 도구 | 가격 | 이름을 바꾼 JPG의 RAW를 찾나요? |
|---|---|---|
| **Raw Cleanup** | **무료** | **예, 카메라와 촬영 시각으로 찾습니다. 실제 테스트에서 288장 중 285장** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | 아니요, 공식 페이지 설명 기준 |
| [dRAW](https://foxp.github.io/dRAW) | 무료 | 아니요, 파일 이름으로 찾습니다 |

2026년 12월 30일에 확인했습니다. Pair Cleaner는 창이 있고 Mac에서도 됩니다. Raw Cleanup은 명령줄에서 씁니다.

다른 실제 행사에서 RAW 1,932개(56 GB)를 확인하는 데 37초가 걸렸습니다. 납품한 JPG 45장 중 RAW와 이름이 같은 것은 없었지만 Raw Cleanup은 41장을 찾고 같은 초에 찍은 RAW 70개를 모두 남겼습니다. 나머지 4장은 촬영 날짜가 없어 멈추고 알려 주었습니다.

## 자주 묻는 질문

**날짜가 없는 JPG가 있으면 왜 멈추나요?** 해당 RAW를 알아볼 수 없어 사용하지 않은 것처럼 보이기 때문입니다. 메타데이터를 포함해 내보내거나, 이번 촬영의 파일이 아니라면 `--allow-undated`를 추가하세요.

**Lightroom 카탈로그가 바뀌나요?** 아니요. Lightroom에는 옮긴 사진이 누락된 것으로 표시되며, `--undo`로 되돌릴 수 있습니다.

**별점이나 색상 레이블을 보나요?** 아니요. 내보낸 JPG가 있는지만 봅니다.

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

카메라 모델, RAW 형식, 표시된 메시지를 [issue](../../issues)로 알려 주세요. 고객 사진이나 파일 목록이 담긴 `_raw_cleanup.csv`는 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 직접 맡은 유료 사진·영상 작업을 포함해 무료로 쓸 수 있습니다. 판매하거나 서비스로 제공하거나 상용 제품에 넣으려면 먼저 [issue](../../issues)로 문의하세요. Adobe, Nikon, Canon, Sony, ExifTool와(과) 관련 없는 독립 프로젝트입니다. 사용에 따른 책임은 사용자에게 있습니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/analog-background-black-camera-214500/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
