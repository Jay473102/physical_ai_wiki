# 산업별 실제 동작 가능성 분석

tags: #persona-ai #usecase-readiness #welding #grinding #inspection #shipbuilding

## 판단 기준

공개 자료를 기준으로 각 작업을 5단계로 분류했다.

- A: 고객 현장에서 반복 운전 KPI 공개
- B: 고객 현장 파일럿/테스트 공개
- C: MOU/공동개발/프로토타입 목표 공개
- D: 회사 웹사이트/채용 기반 개발 목표
- E: 공개 근거 부족

## 요약표

| 작업 | 공개 성숙도 | 근거 | 사전 판단 |
|---|---:|---|---|
| 조선소 용접 | C | HD Hyundai MOU, 2026년 말 프로토타입/2027년 테스트 목표 | 가장 중요한 1차 적용 분야. 아직 양산/현장 KPI 없음 |
| 파이프 용접/6G | D | 공식 pipe welding 페이지의 개발 목표 | 기술적으로 가능성을 주장하나 검증 데이터 미공개 |
| 조선소 검사 | C | ABS MOU, 로봇 데이터/remote survey 표준 개발 | 상용 검사보다 표준/데이터 수집 단계 |
| 그라인딩/표면처리 | D~E | pipe welding 페이지에 grinding grit 환경 언급, 브로셔에 fabric maintenance tooling | 명시적 데모/공정 KPI 없음. welding 후처리/표면 유지보수 모듈 가능성 수준 |
| 금속 fabrication | D | RaaS 브로셔의 fabricator, welding and metal fabrication | 용접과 인접한 목표 시장. 실제 작업 범위 확인 필요 |
| 건설/builder | D | 공식 사이트/브로셔의 builder, construction site | 구체 작업, 안전 기준, 현장 실증 미공개 |
| 에너지 설비 점검/정비 | D | 공식 사이트의 pipe welding, equipment inspection, platform maintenance | 접근성/안전 가치 큼. offshore/refinery 실증 확인 필요 |
| 제조/조립/물류 | D | 브로셔의 assembler, material handling/logistics | 경쟁사 대비 공개 실적 약함. 기술 스택상 개발 가능성은 있음 |
| 광업 | D | 공식 사이트의 miner persona | 컨셉/목표에 가까움. 실제 실증 근거 부족 |

## 용접 기술 요소별 분석

용접은 Persona의 가장 강한 산업 메시지다. HD Hyundai MOU가 있어 고객 문제와 데이터 접근 가능성은 높아 보인다. 다만 "실제로 동작한다"는 관점에서는 프로토타입 완료 목표가 2026년 말이고 현장 테스트/상용화가 2027년으로 제시되어 있어, 2026-05-17 현재 공개 근거상 production-ready로 보기는 어렵다.

필요 요소:

- 자세/접근: 1G~6G, overhead, confined space, pipe rack 접근, 선체 내부 이동.
- 시각: arc/puddle vision, seam tracking, high dynamic range/UV/스패터 대응.
- 제어: torch angle, travel speed, oscillation, standoff distance, bead consistency.
- 힘/접촉: torch cable drag, 작업 자세 유지, 팔-몸통-다리 coordinated control.
- 공정 데이터: WPS/PQR, interpass temperature, current/voltage/wire feed/gas flow 로그.
- 품질 검증: X-ray/UT/visual inspection, defect taxonomy, repair rate, first-pass yield.

미팅에서 확인할 것:

- 현재 실제로 arc-on 용접을 했는지, 어느 소재/두께/자세에서 몇 시간 했는지.
- welding path AI training data는 HD Hyundai Robotics가 어떤 형태로 제공하는지.
- 로봇이 직접 path를 생성하는지, human-programmed path를 추종하는지, 원격조작 기반인지.

## 그라인딩/표면처리 분석

Persona 공개 자료에는 "grinding" 자체의 데모나 공정 설명은 거의 없다. Pipe welding 페이지는 TIG starts, grinding grit 같은 혹독한 환경을 언급하고, 브로셔는 industrial tooling modules for welding and fabric maintenance를 언급한다. 따라서 그라인딩은 독립 제품이라기보다 용접 전후처리/표면 유지보수 tool module 후보로 보는 것이 타당하다.

그라인딩에 필요한 요소:

- 표면 결함 인식: 3D scanning, segmentation, defect detection.
- 경로 계획: 곡면/모서리/비정형 표면 coverage planning.
- 힘 제어: 일정 접촉력, compliance, tool wear 보상.
- 안전: 불꽃/분진/소음/반동, cable management.
- 품질: 제거량, 표면 조도, 과삭 방지, 열영향 최소화.

판단: 공개 근거상 C 이하가 아니라 D~E다. 업체 미팅에서 "grinding은 실제 개발 범위인가, fabric maintenance에 포함되는가, 용접 후 비드 정리까지 목표인가"를 확인해야 한다.

## 검사/인증 데이터 분석

ABS MOU는 Persona의 중요한 차별점이다. 단순히 로봇을 걷게 하는 것이 아니라, 선급/인증기관이 요구하는 데이터 타입과 품질 기준을 함께 만들겠다는 방향이다. 조선소에서 로봇 검사 데이터가 상용 가치를 가지려면 센서 정확도보다 traceability, timestamp, calibration record, digital twin linkage, defect evidence, audit trail이 중요하다.

판단: 검사 use case는 용접보다 빠른 실증이 가능할 수 있다. 다만 ABS 발표는 "develop inspection technologies"와 "collecting data to support classification" 단계로, 승인된 원격검사 상용 서비스라고 보기는 이르다.

