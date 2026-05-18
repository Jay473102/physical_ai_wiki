# Physical AI 관점 기술 보유/추정 역량

tags: #persona-ai #physical-ai #embodied-ai #robot-learning

## Physical AI 정의

이 문서에서는 Physical AI를 "디지털 AI가 실제 물리 세계의 센서, 로봇 바디, 액추에이터, 작업 도구, 안전 제약과 결합되어 현장 작업을 수행하는 시스템"으로 본다. BMW는 physical AI를 AI agents가 판단/학습/제어하고 humanoid가 이를 물리 움직임으로 변환하는 구조로 설명한다.

## Persona AI의 보유/개발 추정 역량

| 영역 | 근거 | 해석 |
|---|---|---|
| Humanoid hardware | 창업자 경력, 공식 사이트, NASA hand IP 상용화 주장 | 로봇 하드웨어 설계 역량은 강한 편으로 추정 |
| Dexterous hands | NASA robotic hand IP, hand designer/team | 용접/툴 사용용 손/그리퍼가 핵심 차별점일 가능성 |
| Locomotion | Jerry Pratt/IHMC 배경, locomotion control 채용/팀 | 보행/균형은 내부 핵심 역량으로 보임 |
| Manipulation | manipulation 채용: dual-arm, in-hand, force/motion, visual/tactile servoing | 고자유도 팔/손 작업을 직접 개발 중 |
| Perception | LiDAR/camera/depth/IMU fusion, scene understanding | 비정형 현장 인식 스택 개발 중 |
| Robot learning | ML 공고: BC, RL, world models, real-world deployment | learning stack은 초기 구축 중으로 보임 |
| Simulation/digital twin | Isaac Sim, Omniverse, OpenUSD, synthetic data, CI/CD | Physical AI 검증 인프라를 핵심으로 잡음 |
| Industrial tooling | welding/fabric maintenance modules, Vazil welding tool 협력 | 용접 툴은 파트너와 공동 개발 구조 |
| Certification data | ABS MOU | 조선소 검사용 데이터 품질/표준을 선점하려는 전략 |
| Teleoperation | 팀 명단에 Teleoperation Lead/Intern | 초기 데이터 수집, 원격 감독, fallback 운용에 중요할 가능성 |

## 특장점

1. Vertical-first 전략
   Persona는 범용 가사/물류보다 조선, 에너지, 용접처럼 인력난과 위험도가 큰 분야를 전면에 둔다. 고객 pain point가 크고 비용 지불 여력이 있는 산업이다.

2. 창업자-문제 적합도
   NASA Valkyrie, IHMC 보행, Figure, Nauticus 등 극한 환경/휴머노이드/상용화 경험이 연결된다. 초기 회사치고 기술 리더십 신뢰도가 높다.

3. 표준기관과의 초기 접점
   ABS와 함께 로봇 데이터가 선급/인증에 쓰이기 위한 기준을 검토하는 것은 조선소 도입 장벽을 직접 겨냥한다.

4. 시뮬레이션과 현장 데이터 결합 방향
   Isaac/Omniverse/OpenUSD 기반 디지털 트윈, synthetic data, behavior CI/CD는 Physical AI 배치의 필수 인프라다.

5. RaaS 모델
   고객의 CAPEX 부담을 낮추고, 로봇 성능 개선/소프트웨어 업데이트/교육을 패키지화할 수 있다.

## 리스크와 검증 포인트

- Ruggedization: 열, 스패터, EMI, 분진, 염분, 충격 환경에서 전장/액추에이터/센서가 얼마나 버티는지 공개 데이터가 없다.
- Autonomy level: 완전 자율과 원격조작 기반 공유자율은 사업성 차이가 크다.
- Welding quality: 용접은 bead 외관보다 검사 합격률, repair rate, WPS 준수가 핵심이다.
- Cycle time: 휴머노이드가 사람보다 느리면 위험 작업 대체 외에는 경제성이 약해질 수 있다.
- Safety certification: 사람 옆에서 arc-on/그라인딩/중량물을 다루는 안전 인증 경로 확인이 필요하다.

