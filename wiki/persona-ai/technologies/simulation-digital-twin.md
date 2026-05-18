---
type: technology
status: active
updated: 2026-05-17
tags:
  - simulation
  - digital-twin
  - isaac-sim
  - omniverse
sources:
  - S11
  - S12
---

# Simulation and Digital Twin

## 핵심 요약

Persona AI의 채용 공고는 [[physical-ai]] 개발 인프라로 NVIDIA Isaac Sim, Omniverse, OpenUSD, synthetic data, behavior-level CI/CD를 중요하게 본다. 이는 고객 현장 배치 전에 shipyards, steel fabrication plants, industrial sites를 디지털 트윈으로 재현해 행동을 검증하려는 방향이다.

## 공개 스택

- NVIDIA Isaac Sim / Isaac Lab.
- NVIDIA Omniverse.
- OpenUSD.
- PhysX, MuJoCo, Bullet, Drake.
- synthetic data generation.
- Docker, CI/CD.
- robot models, tools, workpieces, facility environments.

## 의미

휴머노이드 현장 배치에서는 단일 데모보다 regression test가 중요하다. welding, navigation, manipulation behavior를 시뮬레이션에서 반복 검증하고 실패 조건을 축적해야 실제 하드웨어 손상과 현장 리스크를 줄일 수 있다.

## 연결 문서

- [[robot-learning-stack]]
- [[persona-ai-physical-ai-capabilities]]
- [[humanoid-welding]]

## 검증 필요

- 실제 고객 CAD/scan 기반 디지털 트윈을 쓰는지.
- sim-to-real gap을 열, EMI, spatter, cable drag까지 모델링하는지.
- simulation CI/CD가 하드웨어 배포 gate로 쓰이는지.

