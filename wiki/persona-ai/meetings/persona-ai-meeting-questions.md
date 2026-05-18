---
type: meeting
status: active
updated: 2026-05-17
tags:
  - meeting-questions
  - due-diligence
sources:
  - S01
  - S02
  - S04
  - S05
  - S08
  - C01
  - C02
---

# Persona AI Meeting Questions

## 현재 기술 성숙도

- 현재 실제 로봇 하드웨어는 몇 대가 조립/운전 중인가?
- 공개 이미지/영상 중 렌더, 시뮬레이션, teleop, autonomous를 구분해 달라.
- 2026년 말 pre-production unit의 정확한 정의는 무엇인가?
- Q3 2027 deployment는 고객 현장 파일럿인가, 유상 상용 운전인가?
- NASA/JSC heritage 중 Persona 제품에 실제 이전된 IP, 설계, 제어 코드, 인력 경험은 무엇인가?

## 하드웨어/제어/IP

- 현재 actuator 구조는 SEA, quasi-direct drive, harmonic/planetary 기반 중 무엇인가?
- force control bandwidth, torque tracking error, latency는 어느 수준인가?
- hand DOF, payload, tactile resolution, tool cycle-life는?
- RFM 기반 AI control이 있다면 VLA end-to-end인지, planner+skill+classical control인지?
- OOD 상황, near-miss, safety rollback 기준과 실패 로그를 공유할 수 있는가?

## 용접

- 어떤 용접 공법이 1차 목표인가: GMAW, FCAW, GTAW/TIG, SAW, hybrid?
- 목표 작업은 plate, fillet, butt joint, pipe, 6G 중 무엇인가?
- 현재 arc-on 테스트를 했는가? 소재, 두께, 자세, 총 시간, NDT 결과는?
- HD Hyundai Robotics의 welding-path AI training data는 어떤 형식인가?
- 로봇이 seam을 자동 인식해 path를 생성하는가, offline path를 보정하는가?
- WPS/PQR/작업자 자격/로봇 자격 인증은 어떻게 처리할 계획인가?
- torch angle, travel speed, standoff, seam tracking error의 내부 benchmark는?

## 그라인딩/후처리

- 그라인딩은 제품 로드맵에 있는가, welding/fabric maintenance의 보조 기능인가?
- 목표는 weld bead dressing, surface prep, rust removal, coating removal, polishing 중 무엇인가?
- force control과 dust/spark/safety 대응은 어떻게 설계 중인가?
- vibration 상황에서 force tracking error, surface roughness, removal rate를 측정한 내부 데이터가 있는가?

## 검사/ABS

- ABS와의 첫 joint development project deliverable은 무엇인가?
- 로봇 검사 데이터가 어떤 선급/인증 절차에 쓰이는 것을 목표로 하는가?
- 데이터 품질 기준은 calibration, timestamp, pose accuracy, image resolution, audit trail 중 무엇이 핵심인가?

## 사업성/운영

- RaaS 가격 구조는 시간당, 월 구독, 작업량, 성과 기반 중 무엇인가?
- 고객에게 보장하는 uptime/SLA가 있는가?
- 소모품, torch, cable, sensor cleaning, actuator maintenance 비용은 누가 부담하는가?
- 기존 자동화 대비 ROI 기준은 cycle time, safety incident reduction, rework reduction 중 무엇인가?

## 연결 문서

- [[persona-ai-meeting-brief]]
- [[open-questions-and-risks]]
- [[robotics-as-a-service]]
- [[milestone-gated-poc]]

