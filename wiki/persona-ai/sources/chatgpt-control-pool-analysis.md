---
type: source-summary
status: active
updated: 2026-05-17
tags:
  - source-summary
  - chatgpt
  - nasa-heritage
  - due-diligence
source_file: raw/persona-ai/sources/chatgpt/PersonaAI_NASA_Humanoid_Control_Pool_Analysis.pptx
---

# ChatGPT Source Summary: NASA Humanoid Control Pool Analysis

## 핵심 요약

이 PPT는 Persona AI의 기술 실체를 "NASA/JSC humanoid hardware 경험 + IHMC locomotion/control 경험 + 산업 현장 PoC"라는 관점에서 평가한다. 결론은 긍정과 주의가 명확하다. 인력 풀과 기술 heritage는 강력하지만, 투자/협력 판단은 논문이나 데모가 아니라 현장 KPI로 검증해야 한다.

## 주요 주장

- [[nasa-jsc-humanoid-heritage]]: Valkyrie/Robonaut 계열 경험은 거친 인간 환경에서 mobile manipulation을 수행하는 데 유리하다.
- [[ihmc-locomotion-whole-body-control]]: 조선소·철강소의 불균일한 바닥, 케이블, 공구 반력에서는 전신제어와 균형이 AI 모델보다 먼저 중요하다.
- [[dexterous-hand-tool-use]]: Persona의 차별점은 걷는 로봇 자체보다 torch, grinder, belt 같은 도구를 다루는 손·촉각·힘제어에 있다.
- [[industrial-hardening]]: 열, 스패터, 분진, EMI, 충격, 낙상 회복, 정비성이 실험실 데모와 현장 운영을 가른다.
- [[milestone-gated-poc]]: equity-first 접근보다 milestone-gated PoC가 합리적이다.

## Risk Framing

PPT는 용접/그라인딩을 "움직임" 문제가 아니라 "공정 품질" 문제로 정의한다. torch를 잡는 것과 NDT 합격률을 반복적으로 내는 것은 완전히 다른 성숙도다.

확인해야 할 숫자:

- NDT pass rate.
- rework rate.
- arc-on time.
- seam tracking error.
- human intervention rate.
- tool 교체/소모품 처리 방식.
- uptime, MTBF, SLA.

## AI/RFM 관련 메모

PPT는 RFM 기반 AI control claim을 중요하게 보지만, 공개 아키텍처·데이터·벤치마크가 없으므로 DD에서 internal benchmark와 실패 로그를 요구해야 한다고 본다.

## Wiki 반영

- [[persona-ai-physical-ai-capabilities]]
- [[humanoid-welding]]
- [[grinding-surface-treatment]]
- [[open-questions-and-risks]]
- [[persona-ai-meeting-questions]]
- [[milestone-gated-poc]]

