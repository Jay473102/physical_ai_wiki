---
type: technology
status: active
updated: 2026-05-17
tags:
  - robot-learning
  - perception
  - manipulation
  - locomotion
sources:
  - S09
  - S10
  - S11
  - S12
---

# Robot Learning Stack

## 핵심 요약

Persona AI의 AI 기술 스택은 로봇 인식, 조작, 보행, 시뮬레이션, 학습 파이프라인이 결합된 형태다. 채용 공고 기준으로 C++/Python, PyTorch/JAX/TensorFlow, OpenCV, ROS/ROS 2, LCM, MoveIt!, Drake, Isaac Sim, MuJoCo 등이 등장한다.

## Layered View

| Layer | 공개 키워드 | 의미 |
|---|---|---|
| Perception | LiDAR, camera, depth, IMU, sensor fusion, scene understanding | 현장 인식과 안전 |
| Manipulation | grasping, trajectory optimization, force/motion control, visual/tactile servoing | 도구 사용과 정밀 작업 |
| Locomotion | bipedal walking, balance, gait planning | 사람용 현장 접근성 |
| Learning | behavior cloning, reinforcement learning, world models, VLA | skill 학습과 일반화 |
| Simulation | Isaac Sim, Omniverse, OpenUSD, MuJoCo | 배치 전 검증과 synthetic data |
| Ops | cloud, data pipelines, model monitoring, CI/CD | RaaS와 fleet improvement |

## 연결 문서

- [[physical-ai]]
- [[simulation-digital-twin]]
- [[humanoid-welding]]
- [[persona-ai-meeting-questions]]

