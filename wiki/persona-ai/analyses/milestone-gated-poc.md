---
type: analysis
status: active
updated: 2026-05-17
tags:
  - poc
  - due-diligence
  - investment
sources:
  - chatgpt-control-pool-analysis
  - chatgpt-tech-dd-v2-official-sources
---

# Milestone-Gated PoC

## 핵심 요약

PPT 두 개는 Persona AI에 대해 equity-first 접근보다 milestone-gated PoC가 합리적이라고 본다. 기술 인력 풀은 강력하지만, 상용 physical AI는 내부 benchmark, 현장 KPI, 데이터 권리, safety case가 확인되어야 한다.

## 추천 게이트

| Gate | 확인할 것 |
|---|---|
| Internal technical review | RFM/AI control 구조, controller architecture, hand/control 성능 리포트 |
| Fixed use case | 용접, 검사, 그라인딩, coil/belt 중 하나를 명확히 고정 |
| Success KPI | NDT pass rate, intervention rate, uptime, MTBF, near-miss 기준 |
| Data/IP rights | 고객 데이터 재사용권, 실패 로그 접근권, 모델 학습 권리 |
| Field economics | RaaS 단가, support staff 수, SLA, 정비 계획 |

## 낮은 리스크 순서

PPT는 용접 전체 자동화보다 inspection/data collection 또는 coil/belt 협업처럼 QA-risk가 낮은 use case부터 시작하는 편이 현실적이라고 제안한다. 이 주장은 현재 Persona의 공개 KPI 부족과 잘 맞는다.

## 연결 문서

- [[persona-ai-meeting-brief]]
- [[persona-ai-meeting-questions]]
- [[open-questions-and-risks]]
- [[technology-readiness-by-use-case]]

