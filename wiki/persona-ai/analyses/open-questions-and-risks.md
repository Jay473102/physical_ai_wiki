---
type: analysis
status: active
updated: 2026-05-17
tags:
  - risks
  - due-diligence
  - open-questions
sources:
  - S01
  - S02
  - S04
  - S05
---

# Open Questions and Risks

## 핵심 요약

Persona AI의 공개 내러티브는 매력적이지만, 미팅 전 가장 중요한 리스크는 "목표 기능"과 "현장 검증된 기능"의 경계다. 특히 용접과 그라인딩은 일반 pick-and-place보다 훨씬 어렵고 안전/품질/인증 리스크가 크다.

## Key Risks

- Technical readiness: 현재 하드웨어가 실제로 무엇을 할 수 있는지 불명확.
- Autonomy ambiguity: teleop, shared autonomy, supervised autonomy, full autonomy 구분 필요.
- Welding quality: bead demo가 아니라 NDT pass rate, repair rate, WPS/PQR 준수가 핵심.
- Ruggedization: 열, EMI, spatter, grinding dust, saltwater, vibration 내구성 데이터 필요.
- Safety: 사람 옆에서 arc-on/grinding 작업 시 functional safety와 작업장 격리 기준 필요.
- Unit economics: RaaS 유지보수, uptime SLA, 소모품, 현장 support 비용이 사업성 좌우.
- Competitive proof gap: Figure/Agility는 공개 KPI가 있으나 Persona는 아직 MOU/로드맵 중심.
- Heritage transfer gap: [[nasa-jsc-humanoid-heritage]]와 [[ihmc-locomotion-whole-body-control]]은 강점이지만, 상용 MTBF, field service, unit economics로 자동 전이되지 않는다.
- AI/RFM opacity: PPT에 따르면 RFM 기반 AI control claim은 중요한 신호지만, 아키텍처·데이터 규모·OOD failure handling·safety rollback 공개가 없다.

## 연결 문서

- [[persona-ai-meeting-questions]]
- [[technology-readiness-by-use-case]]
- [[competitor-landscape]]
- [[milestone-gated-poc]]
