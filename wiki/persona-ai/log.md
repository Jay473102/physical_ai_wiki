---
type: log
status: active
updated: 2026-05-17
tags:
  - persona-ai
  - log
---

# Persona AI Wiki Log

## [2026-05-17] ingest | Persona AI initial public-source research

- Persona AI 공식 사이트, RaaS 브로셔, PRNewswire, ABS/WorkBoat, IEEE Spectrum, Ashby 채용 공고, 경쟁사 공개 자료를 바탕으로 초기 조사 노트를 작성했다.
- 초기 산출물은 `docs/persona-ai/`와 `data/persona-ai/`에 생성되었다.

## [2026-05-17] refactor | Convert research notes to LLM Wiki structure

- `wiki.md` 패턴을 반영해 `raw/persona-ai/sources/`와 `wiki/persona-ai/` 구조를 만들었다.
- `schema.md`, `index.md`, `log.md`를 추가했다.
- 회사/파트너/경쟁사 entity page, Physical AI/industrial humanoid/RaaS concept page, 용접/그라인딩/검사/시뮬레이션/로봇러닝 technology page, readiness/경쟁/미팅 분석 page를 생성했다.

## [2026-05-17] ingest | ChatGPT PPT DD files under raw/persona-ai/sources/chatgpt

- `chat1.md`, `chat2.md`는 0바이트라 ingest할 텍스트가 없음을 확인했다.
- `PersonaAI_NASA_Humanoid_Control_Pool_Analysis.pptx`와 `PersonaAI_NASA_Humanoid_Tech_DD_v2_official_sources.pptx`의 slide text를 추출해 source summary page로 정리했다.
- 새 노드: [[chatgpt-control-pool-analysis]], [[chatgpt-tech-dd-v2-official-sources]], [[nasa-jsc-humanoid-heritage]], [[ihmc-locomotion-whole-body-control]], [[series-elastic-actuation]], [[dexterous-hand-tool-use]], [[industrial-hardening]], [[milestone-gated-poc]].
- PPT 내 POSCO, Under Armour, SSE 등 기존 raw registry에 원문이 없는 claims는 별도 원문 추가 전까지 needs-verification으로 취급한다.

## [2026-05-17] ingest | User-provided YouTube video kmD-JbJV40o

- URL: https://www.youtube.com/watch?v=kmD-JbJV40o
- 웹 도구와 로컬 환경에서 영상 제목/설명/자막/프레임을 안정적으로 확인하지 못했다.
- `raw/persona-ai/sources/youtube/kmD-JbJV40o.md`와 [[youtube-kmD-JbJV40o]]를 생성했다.
- 캡처, timestamp, transcript 확보 전까지 `needs-review`로 취급하며, 보고서에는 최신 하드웨어/데모 관찰 자료 후보로만 반영한다.

## [2026-05-17] update | Local YouTube Gen 1 hardware analysis added

- `raw/persona-ai/sources/youtube/Persona AI/w gen1`에 timestamp 포함 Gen 1 하드웨어 분석문이 추가된 것을 확인했다.
- 영상 제목은 로컬 분석문 기준 "Persona AI: What’s Different in Their Waist Design"이며, waist, double bearing, arm DOF, Gen 2 hand, welding torch grasp 설계를 분석한다.
- [[youtube-kmD-JbJV40o]]를 `partially-reviewed`로 변경하고, [[gen1-hardware-design]]을 추가했다.
- 이 자료는 원문 transcript가 아닌 2차 분석문으로 보이므로, 설계 방향성 근거로만 사용하고 성능/KPI 증거로 확장하지 않는다.
