---
type: technology
status: active
updated: 2026-05-17
tags:
  - series-elastic-actuator
  - torque-control
  - force-control
sources:
  - chatgpt-tech-dd-v2-official-sources
---

# Series Elastic Actuation

## 핵심 요약

Series Elastic Actuator 기반 torque control은 휴머노이드가 사람 주변에서 안전하게 힘을 내고 접촉 작업을 수행하는 데 중요한 기술이다. PPT는 Valkyrie 관련 공개 논문을 근거로 torque resolution, torque tracking error, bandwidth 같은 수치를 언급하며, 용접·그라인딩·중량물 주변 작업에서 compliance와 force control의 중요성을 강조한다.

## Persona AI에 주는 의미

[[humanoid-welding]]과 [[grinding-surface-treatment]]은 위치 제어만으로 되지 않는다. torch standoff, grinder contact force, tool reaction torque, 사람 근처 안전 접촉을 다루려면 전신제어와 actuator-level force/torque control이 필요하다.

## DD 질문

- Persona 현재 actuator architecture는 SEA인가, quasi-direct drive인가, harmonic/planetary 기반인가?
- force control bandwidth와 latency는 얼마인가?
- grinder vibration과 welding cable drag 상황에서 torque tracking error가 어떻게 변하는가?
- 안전 stop과 compliance mode가 safety-rated인지.

## 연결 문서

- [[ihmc-locomotion-whole-body-control]]
- [[dexterous-hand-tool-use]]
- [[persona-ai-meeting-questions]]

