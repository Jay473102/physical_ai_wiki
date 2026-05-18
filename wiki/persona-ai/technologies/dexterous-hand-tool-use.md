---
type: technology
status: active
updated: 2026-05-17
tags:
  - dexterous-hand
  - tactile-sensing
  - tool-use
  - nasa
sources:
  - chatgpt-control-pool-analysis
  - chatgpt-tech-dd-v2-official-sources
  - V01
---

# Dexterous Hand and Tool Use

## 핵심 요약

Persona AI의 차별점은 단순히 걷는 휴머노이드가 아니라 torch, grinder, inspection sensor, belt/coil handling tool을 다룰 수 있는 손·촉각·힘제어 역량에 있을 가능성이 크다. 공개 PPT들은 NASA Robonaut 2 hand와 NASA robotic hand IP를 핵심 heritage로 정리한다.

## 기술 요소

- 공구 파지 안정성.
- tactile sensing으로 slip/contact 감지.
- force/position 동시 제어.
- tool change와 cable/hose 관리.
- 반복 cycle에서 손가락/그리퍼 내구성.

## YouTube Gen 1 분석문 기반 보강

`raw/persona-ai/sources/youtube/Persona AI/w gen1`은 Persona의 Gen 2 hand teaser가 18 DOF, forearm tendon-driven 구조, 선택적 abduction, 4-bar linkage finger mechanism을 가진다고 분석한다. 또한 사람용 welding torch를 그대로 잡기 위한 hand geometry와 grip support를 강조한다.

이 분석은 Persona가 범용 인간 손 재현보다 산업 도구 파지, 특히 welding torch 같은 실제 작업 도구 호환성을 중시한다는 보고서 논지를 보강한다. 다만 hand 성능 수치, grip force, cycle-life, 열/스패터 보호는 공개되지 않았으므로 실사 확인 대상이다.

## 작업별 연결

- [[humanoid-welding]]: torch angle, standoff, cable drag.
- [[grinding-surface-treatment]]: tool reaction force, vibration, contact force.
- [[inspection-certification-data]]: sensor payload 조작, 검사 자세 유지.
- [[gen1-hardware-design]]: Gen 1/Gen 2 hand design 관찰.

## 검증 필요

- 현재 Persona hand의 payload와 cycle-life.
- tactile sensor resolution과 closed-loop frequency.
- 장갑/외피/열/스패터/분진 보호 구조.
- 공구를 human tool 그대로 쓰는지, 로봇 전용 end-effector를 쓰는지.
