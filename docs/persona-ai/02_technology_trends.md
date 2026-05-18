# 최신 기술 개발 동향

tags: #persona-ai #technology-trends #robotics #welding #simulation

## 2025~2027 공개 로드맵

- 2025-05-07: HD Hyundai, HD KSOE, HD Hyundai Robotics, Vazil과 조선소 용접 휴머노이드 MOU 체결.
- 2025-05-14: 2,700만 달러 pre-seed 투자 발표. shipbuilding 및 industrial manufacturing용 휴머노이드 개발/배치 가속 목적.
- 2025-09-23: ABS와 조선소 검사 기술 및 로봇 데이터 표준 개발 MOU 발표.
- 2026-04: RaaS 브로셔에서 Q3 2027 deployment 목표와 customer leasing program 공개.
- 2026년 말 목표: 공식 사이트 기준 pre-production unit 초기 인도 예상, HD Hyundai MOU 기준 용접 프로토타입 완성 목표.
- 2027년 목표: HD Hyundai MOU 기준 field testing 및 commercialization 시작, RaaS 브로셔 기준 Q3 deployment 목표.

## 기술 개발 방향

1. Rugged humanoid platform
   산업 현장용 구조, 열/EMI/먼지/염분/충격 등 환경 내구성을 강조한다. 파이프 용접 페이지는 200°C preheat zone, EMC shielding, high-torque actuators, flame-retardant skins, liquid-cooled actuators 같은 표현을 사용한다. 다만 이는 현재 검증 완료 스펙이라기보다 개발 목표로 읽어야 한다.

2. Welding-first industrial persona
   HD Hyundai 프로젝트에서 Persona는 humanoid hardware와 AI-based control/learning algorithm을 담당하고, Vazil은 welding tools 및 industrial test environment, HD KSOE는 live shipyard deployment와 field engineering data, HD Hyundai Robotics는 welding-path AI training data와 performance validation을 담당한다.

3. Simulation/digital twin 중심 개발
   채용 공고는 NVIDIA Isaac Sim, Omniverse, OpenUSD, physics-accurate digital twin, behavior-level CI/CD, synthetic data generation을 명시한다. 특히 shipyards, steel fabrication plants, industrial sites의 고객 시설 디지털 트윈을 만들고 welding/navigation/manipulation behavior를 하드웨어 전 검증하겠다는 방향이 분명하다.

4. Perception + manipulation + locomotion 통합
   채용 공고에서 LiDAR/camera/depth/IMU sensor fusion, object recognition, scene understanding, force/motion control, visual/tactile servoing, dual-arm manipulation, in-hand manipulation, loco-manipulation이 반복적으로 나온다.

5. Learning-based robotics
   ML 공고는 behavior cloning for manipulation, reinforcement learning for locomotion, world models, real-world model monitoring, large data collection, cloud training stack을 언급한다. RL 인턴 공고는 IsaacLab/IsaacSim, MuJoCo, motion diffusion models, VLA, imitation learning, sim-to-real modeling을 직접 언급한다.

## 미팅 전 해석

Persona의 기술 동향은 "LLM 챗봇을 로봇에 붙이는 회사"라기보다, 전통 로봇 제어/보행/매니퓰레이션 경험 위에 시뮬레이션, 데이터, 로봇 러닝, 산업용 툴 모듈을 결합하려는 방향이다. 강점은 조선/용접처럼 어려운 산업 vertical을 먼저 잡은 점이다. 리스크는 이 vertical이 너무 어렵고, 공개 자료상 아직 현장 생산 KPI가 없다.

