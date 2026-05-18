---
type: concept
status: active
updated: 2026-05-17
tags:
  - ihmc
  - locomotion
  - whole-body-control
  - jerry-pratt
sources:
  - chatgpt-control-pool-analysis
  - chatgpt-tech-dd-v2-official-sources
---

# IHMC Locomotion and Whole-Body Control

## 핵심 요약

조선소와 철강소에서는 "AI가 무엇을 하라고 판단하는가"보다 먼저 로봇이 넘어지지 않고 힘을 내며 도구 반력과 케이블 장력을 견디는 것이 중요하다. Jerry Pratt/IHMC 계열의 보행·전신제어 경험은 이 지점에서 Persona AI의 강점으로 평가된다.

## 기술 요소

- capture point / DCM 기반 균형 회복.
- whole-body control로 발, 팔, 몸통, momentum 동시 배분.
- series elastic actuator와 torque control을 통한 compliance.
- 공구 반력, 미끄러짐, 불균일 바닥, push disturbance 대응.

## 연결 문서

- [[persona-ai]]
- [[series-elastic-actuation]]
- [[humanoid-welding]]
- [[grinding-surface-treatment]]

## 검증 필요

- 용접/그라인딩 중 공구 반력이 전신 균형에 미치는 영향 측정.
- fall recovery, slip detection, cable drag 대응 벤치마크.
- force control bandwidth와 safety stop policy.

