# 알아야 할 AI/로봇 기술 스택

tags: #persona-ai #tech-stack #robotics-stack #ai-stack

## Persona 관련 공개 스택 키워드

채용 공고와 공식 자료에서 확인되는 핵심 키워드:

- 언어/프레임워크: C++, Python, PyTorch, TensorFlow, JAX
- 로봇 미들웨어: ROS/ROS 2, LCM
- 인식: OpenCV, LiDAR, RGB/depth camera, IMU, point cloud, segmentation, object detection, sensor fusion
- 매니퓰레이션: MoveIt!, Drake, OpenRAVE, trajectory optimization, IPOPT, SNOPT, qpOASES
- 시뮬레이션: NVIDIA Isaac Sim, Isaac Lab, Omniverse, OpenUSD, MuJoCo, PhysX, Bullet, Drake, Gazebo
- 학습: behavior cloning, reinforcement learning, imitation learning, world models, VLA, motion diffusion models, sim-to-real
- 데이터/클라우드: AWS/Azure/GCP, data collection pipelines, model monitoring, synthetic data generation
- DevOps: Docker, CI/CD, behavior-level simulation test pipeline
- 현장 시스템: digital twin, calibration, field engineering data, safety validation, over-the-cloud updates

## Physical AI 아키텍처로 보면

1. Perception layer
   카메라/LiDAR/depth/IMU를 융합해 작업 대상, 사람, 로봇 자세, 장애물, 용접 joint, tool pose를 추정한다.

2. State estimation and calibration
   센서-로봇-툴 좌표계를 계속 보정하고, 열/충격/진동/케이블 장력 같은 오차를 줄인다.

3. Skill policy layer
   걷기, 자세 잡기, torch 접근, seam tracking, grasping, inspection scan 같은 skill을 전통 제어와 학습 기반 policy로 구성한다.

4. Task planning / behavior coordination
   "다음 joint로 이동 → 작업 위치 확인 → fixture/pipe 인식 → 용접/검사 → 결과 로그 → 이동" 같은 절차를 behavior tree 또는 task planner로 묶는다.

5. Simulation and digital twin
   고객 현장을 OpenUSD/Isaac 기반으로 복제하고, 배치 전 collision, reachability, cycle time, 실패 조건을 검증한다.

6. Fleet/RaaS layer
   원격 모니터링, OTA 업데이트, 로그/영상/품질 데이터 관리, 작업자 교육, uptime/SLA 관리가 필요하다.

## 용접 특화 AI 스택

- Seam/joint detection: CAD/digital twin + point cloud + vision alignment
- Weld pool perception: HDR/thermal/arc-filtered camera, spatter robust vision
- Adaptive control: travel speed, torch angle, weave pattern, standoff, current/voltage feedback
- Quality prediction: bead geometry, process parameter 로그, NDT 결과와 defect label 연결
- Human supervision: certified welder가 여러 로봇을 감독하고 intervention할 수 있는 UI

## 미팅 전에 익혀두면 좋은 질문 언어

- "자율 레벨은 teleop, shared autonomy, supervised autonomy, full autonomy 중 어디입니까?"
- "sim-to-real gap을 welding arc, heat, EMI, cable drag에서 어떻게 다룹니까?"
- "용접 품질 KPI는 bead appearance가 아니라 NDT pass rate와 repair rate로 관리합니까?"
- "digital twin은 CAD 기반입니까, 현장 스캔 기반입니까, 양쪽을 합칩니까?"
- "로봇 작업 로그가 ABS/선급 검사 audit trail로 쓰일 수 있습니까?"

