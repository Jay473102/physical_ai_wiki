---
type: technology
status: active
updated: 2026-05-17
tags:
  - welding
  - shipbuilding
  - humanoid
sources:
  - S04
  - S08
  - S10
  - S11
---

# Humanoid Welding

## 핵심 요약

용접은 Persona AI의 가장 강한 공개 적용 분야다. [[hd-hyundai]] MOU를 통해 조선소 용접 휴머노이드 개발 로드맵이 공개됐고, Persona는 hardware와 AI-based control/learning algorithm을 맡는 것으로 발표됐다. 다만 공개 근거 기준으로 현재 단계는 "공동개발/프로토타입 목표"이며, 상용 현장 KPI는 아직 없다.

## 필요한 기술 요소

- 접근성: pipe rack, hull, confined space, overhead, 6G 자세.
- 인식: seam/joint detection, weld pool observation, arc-filtered vision.
- 제어: torch angle, travel speed, oscillation, standoff distance.
- 조작: dual-arm 또는 hand/tool handling, cable drag 대응.
- 품질: WPS/PQR, NDT pass rate, repair rate, bead consistency.
- 안전: arc flash, fume, heat, spatter, 사람과의 공간 분리.

## DD 관점 보강

PPT ingest 후 핵심 문장은 더 선명해졌다. 용접은 "torch를 움직이는 로봇 제어"가 아니라 "공정 품질 보증" 문제다. [[dexterous-hand-tool-use]], [[series-elastic-actuation]], [[ihmc-locomotion-whole-body-control]]은 성공 확률을 높이지만, 최종 판단은 NDT pass rate, bead geometry, seam tracking error, WPS compliance, arc-on time, human intervention rate로 해야 한다.

## Persona AI의 공개 주장

Pipe welding 페이지는 6G precision, real-time puddle feedback, X-ray quality welds, 200°C preheat, EMI, grinding grit 대응을 언급한다. 이 문구들은 개발 방향을 보여주지만, 검증 완료 스펙으로 읽으면 안 된다.

## 연결 문서

- [[technology-readiness-by-use-case]]
- [[hd-hyundai]]
- [[nasa-jsc-humanoid-heritage]]
- [[dexterous-hand-tool-use]]
- [[series-elastic-actuation]]
- [[grinding-surface-treatment]]
- [[inspection-certification-data]]

## 검증 필요

- 실제 arc-on 총 시간.
- 어느 용접 공법과 자세를 우선하는지.
- 원격조작 기반인지, supervised autonomy인지.
- NDT 합격률과 repair rate.
