---
type: report-plan
status: draft
updated: 2026-05-17
based_on:
  - report/persona.ai/guide.md
  - wiki/persona-ai/index.md
  - docs/persona-ai/00_index.md
  - persona.ai/why-persona
  - user-provided LinkedIn post by Nicolaus Radford
  - user-provided YouTube video kmD-JbJV40o
tags:
  - persona-ai
  - report-plan
  - due-diligence
---

# Persona AI 보고서 작성 Plan

## 1. 보고서 목적과 독자

### 목적

Persona AI 방문/실사 전에 회사의 기술 수준을 평가하고, 내부적으로 배워올 만한 기술 축과 반드시 확인해야 할 리스크를 정리한다.

### 독자

AI 분야 임원/상무급 독자. 로봇 하드웨어, 동역학, 제어 기술은 비전공일 수 있으므로 본문에서는 의사결정에 필요한 수준으로 설명하고, 상세 기술 설명은 appendix로 분리한다.

### 핵심 메시지

Persona AI는 NASA/JSC, IHMC 계열의 휴머노이드 하드웨어·전신제어·손/도구사용 역량이 강한 회사로 보인다. 반면 Physical AI 관점의 데이터 축적, action generation, 학습 아키텍처, 산업 작업 특수성 반영 방식은 공개 자료가 부족하다. 따라서 이번 실사의 초점은 "로봇을 잘 만드는 팀인가"를 넘어 "산업 현장 작업을 학습·인지·검증 가능한 AI 시스템으로 만들 수 있는가"를 확인하는 데 있다.

추가로, 채용 공고와 공식 팀 페이지는 Persona의 현재 개발 우선순위를 추론하는 데 중요하다. 공개된 팀/채용 신호를 보면 하드웨어, locomotion/control, manipulation, simulation/digital twin, teleoperation, MLOps, manufacturing architecture, procurement, softgoods/industrial design 쪽 인력이 확인된다. 이는 Gen-1/early production hardware를 빠르게 조립·검증하는 단계로 볼 수 있는 신호다. 다만 이 추론은 제품 성능 증거가 아니라 조직 구성과 hiring signal 기반의 간접 판단으로 표시해야 한다.

## 2. 보고서 추천 목차

### Executive Summary

분량: 1~2쪽

포함 내용:

- Persona AI에 대한 한 줄 평가.
- 강점: NASA/IHMC 기반 하드웨어·제어·손/도구사용 역량.
- 약점/리스크: Physical AI 학습 구조, 산업 작업 인지, 공정 품질 KPI 공개 부족.
- 실사 우선 확인 항목: 데이터 수집, teleoperation/simulation/RL 구조, 용접/그라인딩 KPI, autonomy ratio, safety case.
- 권고: equity-first보다 milestone-gated PoC 접근.

참조 문서:

- `wiki/persona-ai/meetings/persona-ai-meeting-brief.md`
- `wiki/persona-ai/analyses/milestone-gated-poc.md`

### 1. 회사 개요 및 최근 동향

분량: 3~4쪽

포함 내용:

- 설립, 위치: Houston/Pensacola.
- 창업자 및 주요 임원.
- 투자, HD Hyundai, ABS 등 공개 파트너십.
- 2026~2027 공개 로드맵.
- 공식 사이트 disclaimer: 아직 상용 제품이 아니라 development goal/prototype 단계.
- 최신 하드웨어 동향: Nicolaus Radford LinkedIn의 Gen-1 robot batch 포스트, Persona 공식 사이트/팀 페이지, 공개 이미지/영상 기반으로 Gen-1 batch, hardware iteration, manufacturing readiness, softgoods/외피, 조립·테스트 조직 신호를 별도 정리.
- 사용자 제공 YouTube 영상 `kmD-JbJV40o`: 제목/자막/프레임 확인 전까지는 최신 하드웨어/데모 관찰 자료 후보로만 반영.

핵심 톤:

회사 이력은 간결하게. 본 보고서의 중심은 회사 소개가 아니라 기술 수준과 실사 포인트다.

작성 주의:

LinkedIn 포스트는 사용자 제공 URL 기준으로 source registry에 남기되, 현재 웹 접근 제한으로 본문 전문 확인이 어렵다. 사용자가 제공한 포스트 제목/URL과 캡처 또는 직접 확인 가능한 화면을 근거로 최신 하드웨어 동향을 정리하고, 보고서에서는 "LinkedIn 공개 포스트 관찰 기반"으로 근거 등급을 낮춰 표기한다.

YouTube 영상 역시 현재 도구로 제목/설명/자막/프레임을 확인하지 못했으므로, 캡처 또는 transcript 확보 전에는 구체 기술 주장에 사용하지 않는다. 다만 실사 준비용으로 "확인해야 할 공개 데모 자료" 목록에 넣고, 추후 timestamp 기반 관찰표를 업데이트한다.

참조 문서:

- `wiki/persona-ai/entities/persona-ai.md`
- `docs/persona-ai/01_company_profile.md`
- `docs/persona-ai/02_technology_trends.md`
- `raw/persona-ai/sources/source_registry.md`

### 2. 창업자/핵심 인력 평가

분량: 2~3쪽

포함 내용:

- Nicolaus Radford: NASA Valkyrie, Nauticus 등.
- Jerry Pratt: IHMC locomotion/whole-body control.
- NASA/JSC, Robonaut, Valkyrie, hand/tool-use heritage.
- 인력 기반으로 볼 때 기대 가능한 기술 우위.

주요 논지:

이 팀은 humanoid hardware와 control 관점에서는 검증된 경력이 강하다. 특히 산업 현장에서 중요한 것은 화려한 dynamic agility보다 안정적으로 이동하고, 넘어지지 않고, 힘을 제어하고, 도구를 다루는 능력이다. 이 점에서 Persona의 접근은 합리적으로 보인다.

참조 문서:

- `wiki/persona-ai/concepts/nasa-jsc-humanoid-heritage.md`
- `wiki/persona-ai/concepts/ihmc-locomotion-whole-body-control.md`
- `wiki/persona-ai/technologies/dexterous-hand-tool-use.md`
- `wiki/persona-ai/technologies/series-elastic-actuation.md`

### 3. 로봇 하드웨어 및 제어 기술 평가

분량: 4~5쪽

포함 내용:

- 휴머노이드 하드웨어 신뢰도.
- 보행/전신제어/동역학 안정성.
- 손, 촉각, 힘제어, tool-use.
- industrial hardening: 열, 분진, EMI, 충격, 정비성.
- LinkedIn 영상/공개 이미지 기반 관찰은 별도 근거 등급 표시.
- YouTube 영상/공개 데모 기반 관찰은 title, channel, date, timestamp, scene description을 분리해 기록.
- Gen-1 batch 관찰 포인트: 동일 설계 로봇 여러 대가 보이는지, 양산 전 반복 제작 체계인지, 케이블링/외피/관절/손/발/센서 배치가 통합된 수준인지, lab prototype에서 pilot batch로 넘어가는 신호인지.
- 팀 구성 기반 추론: Manufacturing Architect, Procurement, Lead Robotics Technician, Mechanical/Electrical Technician, Softgoods Design Lead, Industrial Design, Controls/Locomotion/Manipulation 인력이 동시에 존재한다는 점은 하드웨어 조립·검증·현장성 개선을 병렬로 진행 중인 신호로 해석.

주요 논지:

Persona의 강점은 "AI가 명령하면 로봇이 물리적으로 안전하고 안정적으로 수행할 수 있는 하드웨어·제어 기반"에 있다. 다만 NASA prototype 경험이 곧바로 낮은 원가, 높은 MTBF, 긴 shift 운영 능력을 의미하지는 않는다.

채용/팀 기반 추론 문단:

공식 팀 페이지와 채용 공고를 보면 Persona는 단순 research prototype 팀이 아니라 manufacturing, procurement, technician, softgoods, industrial design까지 갖춘 early hardware product organization으로 이동 중인 것으로 보인다. 특히 teleoperation lead/intern, MLOps, simulation engineer, manipulation/locomotion/control engineer가 동시에 보이는 점은 "데이터 수집-시뮬레이션-정책 학습-하드웨어 검증" 루프를 만들려는 조직 신호다. 그러나 이 조직 신호는 성능 KPI가 아니므로, 보고서에서는 "긍정적 간접 근거"와 "검증 필요"를 분리한다.

참조 문서:

- `wiki/persona-ai/technologies/industrial-hardening.md`
- `wiki/persona-ai/analyses/persona-ai-physical-ai-capabilities.md`
- `wiki/persona-ai/technologies/robot-learning-stack.md`
- `wiki/persona-ai/technologies/simulation-digital-twin.md`

### 4. Physical AI / 학습 구조 관점 평가

분량: 5~6쪽

포함 내용:

- Physical AI 정의.
- Persona가 공개한 AI/ML stack: perception, manipulation, locomotion, BC/RL/world models/VLA, Isaac Sim/Omniverse/OpenUSD.
- 공개되지 않은 부분: 데이터 축적 방식, action generation, task planning, scheduling, action chunking, policy architecture, failure data loop.
- teleoperation + simulation + RL/IL 가능성은 있으나, 이는 일반론이므로 산업 작업 특수성 반영 여부가 핵심.
- 채용 공고 기반 추론: perception, manipulation, simulation, ML/MLOps, teleoperation 인력/공고가 의미하는 개발 구조를 분석한다.
- 추론 가능한 구조: teleoperation으로 demonstration/failure data 수집, Isaac/Omniverse/OpenUSD digital twin으로 synthetic data와 regression test 생성, manipulation/locomotion skill을 BC/RL로 학습, behavior coordination/task planner로 산업 작업 sequence를 묶는 구조일 가능성.
- 추론의 한계: 실제 모델 아키텍처, 데이터 규모, action representation, policy update cadence, safety fallback, edge deployment 방식은 공개되지 않음.

주요 논지:

Persona는 로봇 하드웨어와 제어 쪽 신뢰도에 비해, AI 학습 아키텍처와 데이터 플라이휠에 대한 공개 근거가 부족하다. 특히 pi0류 VLA/action chunking, behavior cloning, RL, world model, task planner가 어떤 구조로 결합되는지 확인이 필요하다.

채용 공고 기반 분석 프레임:

| 공개 신호 | 추론 가능한 내용 | 보고서상 근거 등급 |
|---|---|---|
| Teleoperation Lead/Intern | 데이터 수집, remote supervision, fallback 운용을 중요하게 보는 단계 | medium |
| Simulation Engineer: Isaac Sim, Omniverse, OpenUSD | 고객 현장 digital twin, sim-to-real, synthetic data, behavior CI/CD 지향 | medium |
| ML/MLOps: BC/RL/world models/VLA/model monitoring | 학습 기반 skill과 현장 배포 후 모델 모니터링을 고려 | medium |
| Perception Engineer: LiDAR/camera/depth/IMU fusion | 산업 현장 인지와 safety perception 개발 | medium |
| Manipulation Engineer: force/motion, visual/tactile servoing | 용접/그라인딩 같은 tool-use 작업 기반 | medium |
| Behavior Coordination Lead | 단일 skill보다 작업 sequence/task execution layer 필요성 인식 | medium |

이 표는 "내부 개발 방향 추론"이지 "기술 완성도 증거"가 아니다.

참조 문서:

- `wiki/persona-ai/concepts/physical-ai.md`
- `wiki/persona-ai/technologies/robot-learning-stack.md`
- `wiki/persona-ai/technologies/simulation-digital-twin.md`
- `docs/persona-ai/06_ai_tech_stack.md`

### 5. 산업 작업별 난이도와 실제 동작 가능성

분량: 5~6쪽

포함 내용:

- 물류/일상 작업과 산업 작업의 차이.
- 용접: seam recognition, weld pool, arc glare, smoke, spatter, torch angle, WPS/PQR, NDT pass rate.
- 그라인딩: force control, vibration, surface roughness, removal rate, tool wear, dust/spark.
- 검사/remote survey: localization, defect detection, audit trail, ABS acceptance.
- 볼팅/체결류 작업: 체결 정도, torque, alignment, defect detection.

주요 논지:

물류나 단순 manipulation은 medium horizon 작업에 가까워 이전/이후 작업 간 의존성이 상대적으로 낮고 정밀도 요구가 낮다. 반면 용접·그라인딩·체결·검사는 작업 길이가 길고, 공정 노이즈가 크며, 인지와 품질 검증 요구가 높다. Persona가 이 산업 특수성을 학습 구조에 어떻게 반영했는지가 실사의 핵심이다.

참조 문서:

- `wiki/persona-ai/analyses/technology-readiness-by-use-case.md`
- `wiki/persona-ai/technologies/humanoid-welding.md`
- `wiki/persona-ai/technologies/grinding-surface-treatment.md`
- `wiki/persona-ai/technologies/inspection-certification-data.md`
- `docs/persona-ai/03_industry_usecase_readiness.md`

### 6. 경쟁사 대비 AI 기술 공개 수준 비교

분량: 3~4쪽

포함 내용:

- Figure AI: BMW 현장 KPI, Helix 등 공개된 AI/robot learning narrative.
- Agility Robotics: GXO 물류 상용 KPI.
- Apptronik: Google DeepMind 협력, 대형 파트너십.
- Boston Dynamics/Tesla: 하드웨어/제조/AI scale 관점.
- Persona: heavy-industry vertical은 강하지만 AI architecture와 현장 KPI 공개는 약함.
- 채용/조직 신호 비교: Persona는 hardware/control/manufacturing 신호가 강하고, AI architecture 공개는 약함. Figure 등은 공개 narrative와 현장 KPI가 상대적으로 많음.

주요 논지:

Persona는 "heavy industry vertical depth"가 장점이다. 하지만 AI 학습 구조와 현장 KPI 공개 수준은 Figure/Agility 등 일부 경쟁사 대비 부족하다. 이 차이를 보고서에서 명확히 설명해야 한다.

참조 문서:

- `wiki/persona-ai/analyses/competitor-landscape.md`
- `docs/persona-ai/05_competitor_comparison.md`

### 7. 실사 핵심 질문 및 확인 자료 요청

분량: 3~4쪽

포함 내용:

- 하드웨어: payload, runtime, MTBF, IP rating, fall recovery.
- 제어: whole-body controller, force control bandwidth, tracking error.
- AI: data pipeline, teleop/sim/field data ratio, model architecture, action generation, safety fallback.
- 용접/그라인딩: NDT pass rate, rework rate, arc-on time, force error, intervention rate.
- 사업성: RaaS 원가, SLA, field service, data/IP rights.
- 채용/조직 신호 검증: 공개된 역할들이 실제 제품 개발 프로세스에서 어떤 책임을 갖는지, Gen-1 batch 이후 하드웨어 iteration 계획이 무엇인지.

주요 논지:

논문 리스트보다 internal benchmark, 실패 로그, 데이터 권리, safety case를 요구해야 한다.

추가 질문:

- Gen-1 robot batch의 생산 수량, 동일 설계 반복성, 테스트 항목은 무엇인가?
- LinkedIn에 공개된 Gen-1 batch는 완전 조립품인가, mechanical/electrical integration prototype인가?
- Gen-1에서 Gen-2 또는 pre-production unit으로 넘어가기 위한 design freeze 기준은 무엇인가?
- teleoperation으로 수집한 데이터가 BC/RL/VLA 학습에 실제 사용되는가?
- simulation에서 통과한 behavior가 하드웨어 배포 gate로 쓰이는가?
- welding/grinding/inspection 중 어느 작업이 가장 먼저 autonomous KPI를 낼 수 있는가?

참조 문서:

- `wiki/persona-ai/meetings/persona-ai-meeting-questions.md`
- `docs/persona-ai/07_meeting_questions.md`

### 8. 결론 및 권고

분량: 1~2쪽

권고 방향:

- 기술 협력/방문 가치는 높음.
- 단, 즉시 대규모 투자나 본계약보다는 milestone-gated PoC 권고.
- 1차 PoC는 용접 전체 자동화보다 inspection/data collection 또는 제한된 welding subtask처럼 KPI를 명확히 잡을 수 있는 범위가 적절.
- 실사 후 판단 게이트: NDT pass rate, autonomy ratio, human intervention rate, uptime/MTBF, unit economics, data reuse rights.

참조 문서:

- `wiki/persona-ai/analyses/milestone-gated-poc.md`
- `wiki/persona-ai/analyses/open-questions-and-risks.md`

## 3. Appendix 구성

### Appendix A. 로봇 제어 기초

- whole-body control.
- force/torque control.
- series elastic actuator.
- capture point / balance recovery.
- 왜 산업 현장에서는 dynamic agility보다 안정 이동과 tracking이 중요한가.

### Appendix B. Physical AI / Robot Learning 기초

- teleoperation data.
- behavior cloning.
- reinforcement learning.
- sim-to-real.
- VLA / pi0류 모델.
- action chunking.
- task planning vs skill policy.

### Appendix C. 용접/그라인딩 공정 KPI

- WPS/PQR.
- NDT/X-ray pass rate.
- bead geometry.
- seam tracking error.
- force tracking error.
- surface roughness/removal rate.
- rework rate.

### Appendix D. 출처 및 근거 등급

- 공식 출처.
- 2차 분석 자료.
- 채용 공고 기반 추정.
- 공개 영상/LinkedIn 기반 관찰.
- 확인 필요 claim.

## 4. 작성 순서

1. `Executive Summary`를 먼저 초안 작성한다.
2. 회사/인력/파트너십 factual section을 작성한다.
3. 하드웨어·제어 강점 section을 작성한다.
4. Physical AI/학습 구조 리스크 section을 가장 공들여 작성한다.
5. 산업 작업별 난이도 section에서 용접/그라인딩/검사 차이를 정리한다.
6. 경쟁사 비교로 Persona의 상대적 위치를 설명한다.
7. 실사 질문과 자료 요청 목록을 보고서 말미에 붙인다.
8. Appendix로 기술 배경 설명을 분리한다.

## 5. 보강 조사 필요 항목

- LinkedIn 영상/이미지 원문 링크 수집 및 timestamp 정리. 특히 Nicolaus Radford의 Gen-1 robot batch 포스트: https://www.linkedin.com/posts/nicolaus-radford_our-gen-1-robot-batch-was-a-good-vintage-activity-7460350683679203328-5LqX
- YouTube 영상 `kmD-JbJV40o`의 제목/채널/게시일/자막/핵심 timestamp 확보: https://www.youtube.com/watch?v=kmD-JbJV40o
- 위 LinkedIn 포스트의 캡처/영상 프레임을 확보해 Gen-1 hardware batch 관찰표 작성: 로봇 대수, 외피/softgoods, 케이블링, 손/발/센서, 조립 상태, 반복 제작성, lab vs pilot batch 수준.
- YouTube 영상도 동일한 관찰표에 반영: 렌더/시뮬레이션/teleop/autonomous 구분, 하드웨어 세대, 작업 장면, 사람 개입 여부, 반복성.
- Persona 공식 `Why Persona` 팀 페이지 기반 조직 역량 표 작성: founder, controls, locomotion, manipulation, hand, electrical, mechanical, manufacturing, procurement, technician, teleoperation, MLOps, softgoods.
- Ashby 채용 공고를 role별로 다시 읽고 "확인된 키워드 / 추론 / 실사 질문" 표로 정리.
- POSCO 관련 Persona 언급 원문 확보.
- Under Armour softgoods/외피 협력 원문 확보 여부 확인.
- Persona의 최신 하드웨어 이미지/영상과 공식 disclaimer 매칭.
- Figure AI의 AI architecture 공개 자료 최신 확인.
- pi0, Helix, GR00T 등 Physical AI 모델과 Persona 공개 정보 비교.

## 6. 채용·팀 구성 기반 추론을 보고서에 넣는 방식

채용 공고와 팀 구성은 중요한 간접 근거지만, 제품 성능 증거는 아니다. 따라서 보고서에는 다음 방식으로 넣는다.

1. Fact: 공식 팀 페이지/채용 공고에서 확인되는 역할과 기술 키워드.
2. Inference: 이 역할 구성이 의미하는 개발 우선순위.
3. Risk: 그럼에도 공개되지 않은 성능/KPI.
4. DD Question: 실사에서 요구할 내부 자료.

예시 문장:

"Persona의 공개 팀 구성은 하드웨어 prototype을 넘어 early productization 단계로 이동 중인 신호를 준다. Manufacturing Architect, Procurement, Lead Robotics Technician, Softgoods Design Lead가 확인되고, 동시에 Teleoperation Lead, MLOps, Simulation, Manipulation, Locomotion 인력이 존재한다. 이는 데이터 수집-시뮬레이션-학습-하드웨어 검증 루프를 의도하는 조직 구성으로 해석된다. 다만 공개 자료만으로는 해당 루프가 실제 용접/그라인딩 KPI로 연결됐는지 확인할 수 없다."

## 7. LinkedIn Gen-1 Hardware Post 반영 방식

사용자 제공 링크:

https://www.linkedin.com/posts/nicolaus-radford_our-gen-1-robot-batch-was-a-good-vintage-activity-7460350683679203328-5LqX

현재 웹 접근 제한으로 본문 전문은 직접 확인되지 않았다. 보고서에는 사용자가 직접 확인한 화면 또는 캡처를 raw source로 추가한 뒤 반영한다.

분석 관점:

- "Gen-1 robot batch"라는 표현은 단일 lab prototype이 아니라 여러 대의 동일/유사 설계 로봇을 제작하는 단계일 가능성을 시사한다.
- batch 제작은 하드웨어 iteration, BOM/procurement, 조립 프로세스, technician workflow, test protocol이 필요하므로 early manufacturing readiness의 긍정 신호다.
- 그러나 batch가 곧 field-ready 또는 commercial-ready를 의미하지는 않는다. 확인해야 할 것은 batch 수량, 동일 설계 반복성, integration completeness, 테스트 시간, failure rate, design freeze 기준이다.

보고서 내 배치:

- 1장 회사/최근 동향: 최신 하드웨어 업데이트로 간단히 언급.
- 3장 하드웨어/제어 평가: Gen-1 batch 관찰표와 팀 구성 근거를 함께 분석.
- 7장 실사 질문: Gen-1 batch의 수량, 테스트 프로토콜, failure log, Gen-2/pre-production 전환 기준을 질문으로 포함.

## 8. YouTube 영상 kmD-JbJV40o 반영 방식

사용자 제공 링크:

https://www.youtube.com/watch?v=kmD-JbJV40o

현재 웹/로컬 도구로 영상 제목, 설명, 자막, 프레임을 확인하지 못했다. 따라서 이 영상은 source registry와 wiki에 `needs-review`로 등록하고, 보고서에는 "추가 확인할 공개 영상 자료"로 반영한다.

분석 관점:

- 영상에 Persona AI 하드웨어가 실제 등장하는지 확인한다.
- 등장한다면 렌더, 시뮬레이션, teleoperation, autonomous 중 무엇인지 구분한다.
- 하드웨어 세대, Gen-1 batch와의 연관성, 외피/케이블링/손/발/센서 구성, 작업 장면을 timestamp별로 기록한다.
- 용접/그라인딩/검사 장면이 있다면 공정 KPI와 연결해 실사 질문으로 전환한다.

보고서 내 배치:

- 1장 회사/최근 동향: 공개 데모/영상 자료 후보로 언급.
- 3장 하드웨어/제어 평가: 영상 기반 관찰표에 포함.
- 7장 실사 질문: 영상 장면이 실제 autonomy인지, teleop인지, simulation replay인지 확인.
