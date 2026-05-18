---
type: technology
status: active
updated: 2026-05-17
tags:
  - persona-ai
  - gen1
  - hardware
  - waist-design
  - hand-design
sources:
  - V01
---

# Persona Gen 1 Hardware Design

## 핵심 요약

사용자 제공 YouTube 영상의 로컬 분석문(`raw/persona-ai/sources/youtube/Persona AI/w gen1`)은 Persona Gen 1 하드웨어가 "산업 현장용 강성, 도구사용, 빠른 prototype iteration"을 중시한다는 해석을 제시한다. 이 내용은 기존 wiki의 [[industrial-hardening]] 및 [[dexterous-hand-tool-use]] 분석과 대체로 일치한다.

다만 이 자료는 영상 원문 transcript가 아니라 2차 분석문으로 보인다. 따라서 설계 방향성 근거로는 유용하지만, 실제 field performance, 용접 품질, autonomy 수준의 증거로 사용하면 안 된다.

## 관찰/분석 포인트

| 항목 | 내용 | 판단 |
|---|---|---|
| 개발 속도 | Gen 1 prototype을 설립 약 12개월 만에 구축했다는 설명 | 빠른 hardware iteration 신호 |
| 산업 현장 지향 | 가정용보다 factory/heavy-duty environment target | Persona 공식 포지셔닝과 일치 |
| 관절 강성 | cantilever 회피, double bearing 구조 강조 | high load/torque rigidity 지향 |
| waist | X-axis first, 두 rotary actuator, differential 가능성 | 독특한 설계. differential은 추정으로 표기 |
| arm | Gen 1 arm은 단순화된 2-DOF shoulder/3-DOF arm | 빠른 개발과 singularity 회피 tradeoff |
| hand | Gen 2 hand teaser: 18 DOF, forearm tendon-driven, selective abduction | tool-use 최적화 방향성 |
| welding torch | human welding torch 파지 고려 | 산업 도구 호환 전략의 긍정 신호 |

## 보고서에 넣을 수 있는 결론

Persona의 Gen 1 하드웨어는 범용 인간동작 재현보다 산업 현장에서 필요한 강성, 안정성, 도구 파지, 빠른 반복 제작을 우선한 설계로 해석된다. 이는 `dynamic agility`보다 안정적 이동과 tool-use가 중요하다는 보고서 방향과 잘 맞는다.

## 과장하면 안 되는 부분

- double bearing과 waist rigidity는 실제 작업 payload/MTBF를 보장하지 않는다.
- hand design은 welding torch grasp 방향성을 보여주지만, 용접 품질이나 NDT pass rate를 보장하지 않는다.
- Gen 2 hand teaser는 Gen 1 deployment readiness와 분리해서 봐야 한다.
- 영상 분석자의 추정과 Persona 공식 claim을 구분해야 한다.

## 실사 질문

- Gen 1의 실제 actuator/waist architecture와 design rationale은 무엇인가?
- double bearing 구조가 어떤 관절에 적용되었고, 목표 payload/torque margin은 얼마인가?
- Gen 1 arm의 DOF 제한은 prototype tradeoff인가, 산업용 제품 전략인가?
- Gen 2 hand의 DOF, actuator placement, grip force, cycle life, heat/spatter protection 수치는?
- 사람용 welding torch를 그대로 쓰는 전략인지, 로봇 전용 tool adapter를 병행하는지?

## 연결 문서

- [[youtube-kmD-JbJV40o]]
- [[industrial-hardening]]
- [[dexterous-hand-tool-use]]
- [[humanoid-welding]]
- [[persona-ai-physical-ai-capabilities]]
