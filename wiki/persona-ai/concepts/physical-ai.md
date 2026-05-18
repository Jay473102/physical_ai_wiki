---
type: concept
status: active
updated: 2026-05-17
tags:
  - physical-ai
  - embodied-ai
sources:
  - S11
  - S12
  - S16
---

# Physical AI

## 핵심 요약

Physical AI는 AI가 서버 안에서 답변만 생성하는 것이 아니라, 센서·로봇 바디·액추에이터·작업 도구·안전 제약과 결합해 실제 물리 세계에서 행동하는 시스템을 뜻한다. Persona AI의 경우 [[industrial-humanoid]] 바디, [[robot-learning-stack]], [[simulation-digital-twin]], 산업용 툴 모듈이 Physical AI의 핵심 구성요소다.

## Persona AI에 적용한 해석

Persona의 공개 채용 신호를 보면 Physical AI를 다음 계층으로 구축하려는 방향이 보인다.

- perception: LiDAR, camera, depth, IMU sensor fusion.
- control: locomotion, manipulation, force/motion control.
- learning: behavior cloning, reinforcement learning, world models, VLA.
- simulation: Isaac Sim, Omniverse, OpenUSD, synthetic data.
- operation: RaaS, OTA updates, fleet training, field monitoring.

## 연결 문서

- [[persona-ai-physical-ai-capabilities]]
- [[robot-learning-stack]]
- [[simulation-digital-twin]]
- [[humanoid-welding]]

## 검증 필요

- Persona가 실제 현장 로봇에서 어떤 AI 모델을 edge/on-device로 돌리는지.
- 작업 계획이 LLM/VLA 기반인지, 전통 task planner/behavior tree 중심인지.
- 원격조작 데이터가 imitation learning으로 연결되는지.

