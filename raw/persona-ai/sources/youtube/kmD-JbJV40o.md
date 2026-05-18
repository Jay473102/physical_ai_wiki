---
type: raw-source-note
status: partially-reviewed
updated: 2026-05-17
source_id: V01
url: https://www.youtube.com/watch?v=kmD-JbJV40o
tags:
  - persona-ai
  - youtube
  - video-source
---

# YouTube Source Note: kmD-JbJV40o

## Status

사용자 제공 YouTube 영상 URL이다. 2026-05-17 현재 웹 검색/웹 open으로 영상 제목, 설명, 자막, 메타데이터를 안정적으로 확인하지 못했다. 로컬 환경에도 `yt-dlp`, `youtube-dl`, `ffmpeg`가 없어 자막/프레임 추출은 수행하지 못했다.

이후 `raw/persona-ai/sources/youtube/Persona AI/w gen1`에 영상 기반으로 보이는 timestamp 포함 2차 분석문이 추가되었다. 해당 분석문은 영상 제목을 "Persona AI: What’s Different in Their Waist Design"으로 기록하고, Scott Walter와 Marwa ElDiwiny의 대담을 바탕으로 Persona Gen 1 하드웨어 설계를 분석한다고 설명한다.

## Report Handling

보고서와 wiki에서는 이 영상을 "사용자 제공 영상 자료, 로컬 2차 분석문 기반으로 부분 확인"으로 등록한다. 구체 기술 주장으로 사용할 때는 아래처럼 구분한다.

- timestamp가 있는 관찰: 보고서에 low~medium 근거로 반영 가능.
- 분석자의 추정: "가능성", "추정", "확인 필요"로 표기.
- 성능 주장: 실제 테스트 수치가 없으면 반영하지 않음.

실제 슬라이드/분석을 더 강화하려면 다음 중 하나가 필요하다.

- 영상 제목/채널/게시일 확인.
- 핵심 장면 캡처.
- 자동 자막 또는 수동 transcript.
- Persona AI 관련 장면의 timestamp.

## Observation Template

추후 영상 확인 시 아래 항목을 채운다.

| 항목 | 관찰 내용 |
|---|---|
| 영상 제목 | Persona AI: What’s Different in Their Waist Design, 로컬 요약문 기준 |
| 채널 | TBD |
| 게시일 | TBD |
| Persona AI 관련성 | Persona Gen 1 하드웨어 waist/arm/hand 설계 분석 |
| 하드웨어 관찰 | double bearing joints, unusual waist axis placement, possible differential transmission, simplified arm DOF, Gen 2 hand teaser |
| teleoperation/simulation/autonomy 단서 | 로컬 요약문에는 명시적 자율/teleop 근거 없음 |
| 용접/그라인딩/검사 관련 장면 | human welding torch grasp 최적화 hand design 언급 |
| 보고서 반영 위치 | 최신 하드웨어 동향, Physical AI 학습 구조, 실사 질문 |
