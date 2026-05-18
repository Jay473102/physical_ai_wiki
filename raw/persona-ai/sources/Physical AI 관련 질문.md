좋습니다. Senior AI Researcher가 Physical AI 관점에서 얻어야할 insight는 단순히 "Persona AI가 휴머노이드를 만들 수 있나?"가 아니라 아래 질문임

> **이 회사가 물리 세계에서 반복적으로 실패하고, 데이터를 모으고, 모델을 개선하고, 안전하게 다시 배치하는 Physical AI loop를 실제로 구축하고 있는가?"

# 1. 먼저 잡아야 할 Physical AI 질문 프레임

최근 로봇 파운데이션 모델 연구는 VLA, 즉 Vision-Language-Action 모델 방향으로 가고 있습니다. RT-2는 웹 규모 vision-language 지식을 로봇 action으로 전이하려는 접근을 제시했고, Gemini Robotics 계열도 vision-language-action 모델과 embodied reasoning을 결합해 물리 세계의 공간/시간 이해와 직접 제어를 목표로 합니다. ([arXiv](https://arxiv.org/abs/2307.15818))

따라서 Persona AI에 던질 질문도 "우리도 VLA 합니다" 라는 답을 듣는 데서 끝나면 안되고, 실제로 action representation, control frequency, failure recovery, sim-to-real, embodiment trasnfer, safety monitor까지 들어가야 합니다. 

Physcial AI는 다음 6개 축으로 봐야함

| 축                       | 물어봐야할 본질                                   |
| ----------------------- | ------------------------------------------ |
| Embodiment              | 몸체, 손, 센서, 구동계가 AI학습에 맞게 설계되었는가            |
| Perception              | 시각,깊이,힘,촉각,prorioception을 물리적으로 해석하는가      |
| Policy                  | 언어/시각 입력을 실제 action으로 어떻게 변환하는가            |
| World model/ Simulation | 미래 상태, 접촉, 실패, 위험을 예측할 수 있는가               |
| Control                 | 학습 모델과 안정적인 whole-body control이 어떻게 연결 되는가 |
| Data flywheel           | 현장 실패 -> 데이터 -> 재학습 -> 배치가 반복되는 구조인가       |

---
# 2. 가장 먼저 던질 핵심 질문

방문 초반에 이 질문을 먼저 던지는게 좋습니다. 

> **"In your definition, what is Physical AI? Is your core thesis a generalist humanoid function model, or a task-specialized industrial autonomy stack?"**

한국어로 풀면

> **"Persona AI가 말하는 Physical AI의 핵심은 범용 휴머노이드 파운데이션 모델입니까, 아니면 조선/에너지/건설 등 특정 산업 작업에 특화된 mbodied autonomy stack 입니까?"**

이 질문이 중요한 이유는 두 접근은 완전히 다릅니다.

**범용 모델 접근** 이면 데이터 다양성, multi-embodiment transfer, language-conditioned generalization 이 중요합니다. Open X-Embodiment 는 22개 robot embodiement와 100만개 이상의 real robot trajectory를 모은 데이터셋을 통해 cross-embodiment robot learnin의 중요성을 보여줍니다. 
([Robotics Transformer X](https://robotics-transformer-x.github.io/))

반면 **산업 특화 접근** 이면 welding, inspection, confined-space mobility, safety certification, process quality metric이 더 중요합니다. Persona AI가 산업용 휴머노이드를 표방한다면, "범용 AI 모델"보다 산업 물리 작업을 얼마나 신뢰성 있게 닫힌 루프로 수행하느냐가 핵심입니다. 

# 3. Architecture 관점 질문

## 3.1 모델 구조 질문

Persona AI 에게 이렇게 물어보면 좋습니다. 
> **"Can you describe your full Physical AI stack from instruction to motor command?"**

세부 질문은 다음입니다. 

| 질문                                                                                                       | 얻어야할 insight                                                             |
| -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| high-level planner와 low-level controller가 분리되어 있나?                                                       | LLM/VLM이 직접 action을 내는지, symbolic planner + policy + controller 구조 인지 확인 |
| VLA 모델을 쓰는가, 아니면 classical robotics stack 위에 learning module을 붙인 구조인가                                    | 기술 정체성 파악                                                                |
| policy output은 joint position, joint velocity, torque, end-effector delta, trajectory primitive  중 무엇인가? | 실제 제어 성숙도 확인                                                             |
| policy inference rate와 low-level control rate는 각각 몇 Hz 인가?                                               | physical deployment 가능성 확인                                               |
| 모델이 robot state, force/torque, tactile IMU, joint encoder를 어떻게 입력으로 받는가                                  | "vision-only AI"인지 "embodied AI"인지 구분                                    |
| language instruction은 어느 단계까지 영향을 미치는가? tasn planning까지만인지, motion generation까지 인지                       | semantic reasoning과 motor control의 결합 수준 확인                              |

여기서 핵심은 **action representation** 입니다.
로봇 Physical AI 의 수준은 모델 이름보다 무엇을 action으로 내보내는지에서 드러납니다. 

예를 들어 "우리는 VLA 모델을 씁니다" 라고 해도, 실제 output이 단순 waypoint 인지, joint trajectory 인지, torque-level command 인지에 따라 기술 깊이가 다릅니다. NVIDIA GR00T N1 은 vision-language module이 환경과 지시를 해석하고, diffusion transformer가 실시간 motor action을 생성하는 dual-system 구조를 제시합니다. 이런 구조와 Persona 의 구조가 어떻게 다른지 비교해서 물어볼 수 있습니다. ([arXiv](https://arxiv.org/abs/2503.14734))


# 4. Embodiment 관점 질문

Phsycial AI에서는 몸이 모델의 일부 입니다. 
휴머노이드에서 손, 팔, 몸통, 발 ,센서 배치는 단순 기계설계가 아니라 AI 학습 가능성을 결정합니다. 

## Houston 에서 물어볼 질문

| 질문                                                                           | 얻어야할 insight                    |
| ---------------------------------------------------------------------------- | ------------------------------- |
| Persona의 humanoid morphology는 어떤 task distribution을 기준으로 설계 됐나?              | 그냥 사람 모양인지, 산업 작업 분포에 최적화 됐는지   |
| welding, inspection, fabrication, assebly 중 어떤 작업이 body design을 가장 강하게 결저했나? | 실제 use case 중심 설계 여부            |
| 손의 dexterity는 어떤 작업에서 필수이고, 어떤 작업에서는 dedicated end-effector가 더 낫다고 보는가?      | robotic hand 가 실용 기술인지 마케팅인지 구분 |
| tool을 hand로 잡는가, tool changer로 결합하는가, 아니면 rm-mounted end-effector인가?         | 조선소 적용 현실성                      |
| robot embodiment가 바뀌면 policy는 얼마나 재학습 해야하나?                                  | embodiment transfer 역량          |
| kinematic tree, URDF, actuator limit, payload limit이 model input으로 들어가는가?    | morphology-aware policy 인지 확인   |


## 더 학술적으로 물어보면?

> **Do you learn an embodiment-conditioned policy? If so, how is the robot morphology represented-URDF tokens, kinematic graph, learned latent embedding, or manually normalized action space?"**

이 질문은 상당이 중요합니다. 
Physical AI 에서 범용성을 주장하려면, 모델이 특정 로봇 하나에 overfit되는 것이 아니라 몸체 차이를 조건을 받아 들일 수 있어야 합니다. 


# 5. Perception 과 state representation 질문
Physical AI 에서 perception은 단순 object detction이 아닙니다. 
로봇이 **무엇이 어디에 있는지** 뿐 아니라, 잡을 수 있는지, 미끄러운지, 닿으면 위험한지, 용접 가능한 seam 인지, 실패하면 어떻게 복구할지 를 알아야 합니다. 

### 질문 리스트

| 질문                                                                                  | 얻어야할 insight                  |
| ----------------------------------------------------------------------------------- | ----------------------------- |
| perception state는 2D image 기반인가, 3D represntation 기반인가?                             | 물리 공간 이해 수준                   |
| depth, stereo, LiDAR, tactile, force/torque, proprioception 중 policy가 실제 사용하는 입력은?  | sensor fusion 수준              |
| object-centric representation을 쓰는가, scene-level latent를 쓰는가?                        | 모델의 일반화 방식                    |
| pose estimation 과 affordance prediction을 분리하나?                                      | "어디에 있다"와 "무엇을 할 수 있다"를 구분하는지 |
| occlusion, reflection, smoke, arc light, saptter 환경에서 perception failure를 어떻게 정의 하나 | 조선소 특수성 대앙                    |
| perception uncertainty가 planning/control에 전달되는가?                                    | 불확실성-aware planning 여부        |
| 실패한 perception case를 어떻게 수집하고 재학습 하나?                                               | data flywheel 존재 여부           |

## 학술적 질문
> **"is your policy conditioned on explicit 3D state, such as object pose, scene graph, occupancy, signed distance field, or implicit latent representation from raw multimodal observations?"**

그리고 이어서 물어보면 좋습니다. 
>**"When perception is uncertain, does the robot actively move to reduce uncertainty, or does it simply fail/pass control to the operator"**

이 질문은 Persona AIㅏ 단순 인식 모델을 쓰는지, 아니면 **active perception** 까지 고려하는지 드러냅니다. 

----

# 6. Action policy / Skill learning 질문

최근 robot learning에서는 diffusion policy, flow matching policy, transforemr policy, VLA policy 등이 많이 쓰입니다. Diffusion Policy는 visumotor policy를 action diffusion process로 표현하고, multimodal action distribution 과 high-dimensional action space를 다루는 장점을 제시했습니다.([arXiv](https://arxiv.org/abs/2303.04137))

## 핵심 질문
| 질문                                                                                                    | 얻어야할 insight             |
| ----------------------------------------------------------------------------------------------------- | ------------------------ |
| low-level skil은 imitation learning, RL, offline RL, diffusion policy, flow matching, MPC 중 무엇으로 학습하나? | 실제 연구 접근                 |
| action horizon은 몇 step 인가? receding horizon 방식인가?                                                     | 정책 안정성                   |
| policy가 multimodal action을 다룰 수가 있는가?                                                                 | 같은 목표에 여러 행동 경로가 있을 때 대응 |
| long-horizon task는 high-level planner + short-horizon skill 조합인가?                                     | 복잡 작업 수행 가능성             |
| skill library가 있는가, 아니면 end-to-end generalist policy인가?                                               | 산업 배치 현실성                |
| 새로운 작업을 가르칠 때 필요한 demonstartion수는?                                                                    | 데이터 효율성                  |
| human demonstration, teleoperation, kinesthetic teaching, simulation data 중 무엇을 쓰나?                   | 데이터 수집 전략                |

## 학술적으로 물어볼 질문
> **"What is the policy class for contact-rich manipulation: diffusion/flow policy, transformer autoregressive policy, behavior cloning with residual control, or model-based MPC with learned residual dynamics?"**

그리고 바로 이어서:
>**Can you show ablation results comparing your learned policy against classical motion planning, imitation learningf baselines, and teleoperation-only baselines?**

이 질문은 굉장히 좋습니다. 
Physical AI 스타트업이 진짜 연구력이 있으면 ablation 을 보여줄 수 있어야 합니다. 
"우리가 더 잘합니다"가 아니라 무엇을 제거했을때 성능이 얼마나 떨어지는지를 보여 줄 수 있어야합니다. 


# 7. World model / Simulation 질문

Physical Ai 의 핵심은 world model 입니다. 
특히 조선소처럼 위험하고 비싼 현장에서는 실제 로봇을 무한정 학습 시킬 수 었기 때문에 simulation 과 synthetic data가 중요합니다. 

Nvidia Cosmos 같은 world foundjation model 계열은 physical AI를 위한 syntehtic data, domain-specific world model, robot-centric simulation을 강조합니다. ([NVIDIA](https://www.nvidia.com/en-us/ai/cosmos/))

## Persona AI 에 질문

| 질문                                                                                      | 얻어야 할 insight                |
| --------------------------------------------------------------------------------------- | ---------------------------- |
| world model은 내부적으로 보유하고 있나, 아니면 simulator만 쓰나?                                          | 예측 모델 수준                     |
| world model 은 video prediction인가, state transition model 인가, contact dynamics model 인가? | 모델의 물리성                      |
| 로봇 action을 조건으로 다음 state를 예측할 수 있나                                                      | closed-loop simulation 가능 수준 |
| contact, slip, collision, tool intection을 예측하나?                                         | welding 특화 수준                |
| simulation 에서 성공한 policy가 real robot에서 실패한 대표 사례는?                                      | sim-to-real honesty          |

## 좋은 학술 질문

> **"Is your world model action-conditioned and robot-centric, or is it primarily agenerative video model for data augmentation?"

이 질문은 매우 중요합니다. 
영상 생성 모델을 world model이라고 부르는 경우가 많지만, Physical AI에 필요한 것은 행동을 넣었을 때 물리 세계가 어떻게 바뀌는지 예측하는 모델입니다. 

또 하나 :

> "How do you quauntify sim-to-real gap? Do you measer it at the perception level, dynamics level, policy success level, or task-quality level?"


이 질문은 simulation이 멋진 데모 인지 실제 배치 도구인지 구분해줍니다. 


# 8. Data flywheel 질문

Physical AI 회사의 진짜 자산은 모델보다 데이터 루프일 수 있습니다. 

Open X-Embodiment와 DROID 같은 연구는 robot learning에서 다양한 환경, 직업, embodiment의 real-world trajectory 데이터가 얼마나 중요한지 보여줍니다. DROID는 76k demonstration trajectories, 약 350시간의 interaction data, 수백 개 scene과 다수 작업을 포함하는 대규모 in-the-wild manipulation dataset 입니다. ([Robotics Transformer X](https://robotics-transformer-x.github.io))




## Persona AI 질문

| 질문                                                                                  | 얻어야할 insight             |
| ----------------------------------------------------------------------------------- | ------------------------ |
| 지금까지 수집한 real robot trajectory는 몇 시간 인가?                                            | 실제 데이터 규모                |
| simulation data, human video, teleoperation data, real robot autonomous data  비중은?  | 데이터 품질                   |
| failure data 를 별도로 mine 하고 있나?                                                      | 실패 학습 역량                 |
| operator intervention은 어떻게 logging 하나?                                              | human-in-the-loop 학습 가능성 |
| HD조선소에서 수집되는 데이터는 Persona general model에 들어가는가, HD-specific model에만 쓰이는가?           | 데이터 권리와 전략               |
| weld log, WPS, sensor data, robot joint data,video, NDT 결과를 하나의 dataset으로 묶을 수 있는가? | welding AI 학습 가능성        |
| data labeling은 manual인가, self-supervised 인가, weak supervision인가?                    | 확장성                      |
| 새 현장에 들어갔을때 few-shot adaptiation이 가능한가                                              | deployment 비용            |

## 반드시 던질 질문
> "What is your data flywheel after deployment? When the robot fails at a shipyard, what exactly gets logged, who labels it, how does it enter training, and how fast can an improved policy be redeployed?"

# 9. Whole-body control 질문

휴머노이드 Physical AI 에서 AI 모델 만큼 중요한 것이 whole-body control 입니다. 
특히 용접은 팔 끝 TCP 정밀도, 자세 안정성 force-control, cable management가 동시에 필요

## 질문 리스트

| 질문                                                                 | 얻어야할 insight |
| ------------------------------------------------------------------ | ------------ |
| learned policy output이 whole-body controller에 어떻게 연결되나             | AI와 제어의 접점   |
| WBC는 QP기반인가, MPC기반인가, impedance control 기반인가?                      | 제어 안정성       |
| balance와 end-effector precision 사이 trade-off를 어떻게 푸나?              | 용접3 품질       |
| contact-rich task에서 force control을 어느 layer가 담당하나?                 | 물리접촉대응       |
| fall prevention은 learned policy인가, model-based controller인가        | 안전성          |
| locomotion과 manipulation이 하나의 policy인가 분리된 stack인가                 | 통합 수준        |
| cable, hose, welding torch 가 dynamcis에 미치는 영향은 controller가 모델링 하나? | 조선소 현실성      |


## 학술적 질문
>**"Do you treat whole-body control as a differentiable layer, a model-based safety layer, or a separate downstream controller that tracks learned policy outputs?"**


이 질문은 Persona가 **end-to-end AI 회사인지"** 아니면 classical control+learned poolicy hybrid 회사인지를 알려줍니다. 

개인적으로는 산업용 휴머노이드에서는 완전 end-to-end 보다 **learning + model-based control + runtime safety monitor** 조합이 더 현실적이라고 봅니다. 그래서 이 질 문에 대한 답이 매우 중요합니다. 


# 10. Safety / Runtime assurance 질문

Physical AI 는 안전이 모델 밖에 있어야함
LLM/VLA가 안전할 것이라고 믿는 구조는 산업 현장에 들어가기 어렵습니다. 

General Robotics 계열도 embodied reasioning과 함께 safety를 별도 주요 이슈로 다루고 있고, Gemini Robotics 1.5발표에서는 고수준 semantic reasonning과 low-level safety subsystem을 결합하는 방향을 설명합니다([Google DeepMind](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world))

## 질문 리스트

| 질문                                                                                     | 얻어야할 insight     |
| -------------------------------------------------------------------------------------- | ---------------- |
| safety는 policy 내부 학습으로 처리하나, 별도 runtime monitor가 있나?                                   | 안전 구조            |
| safety-rated function과 non-safety AI function을 어떻게 구분하는가?                              | 인증 가능성           |
| control barrier function, reachability analysis, collision monitor, e-stop layer가 있는가? | formal safety 수준 |
| language instruction이 위험한 행동을 유발할 때 어떤 layer가 막는가?                                     | semantic safety  |
| 사람, 작업자, supervisor,bystander를 구분해 행동하는가?                                              | 현장 협업 안전         |
| policy uncenrtainty가 높을 때 robot은 slow down, stop, ask human 중 무엇을 하는가                  | 불확실성 대응          |
| near-miss event를 어떻게 logging 하고 학습 하나?                                                 | 안전 데이터 루프        |

## 핵심 질문
> **"Which safety constraints are hard constraints enforced outside the learned policy, and which are soft constraints learned by the model?"**

이 질문에 답을 못하면 Industrial deployment 리스크가 큽니다. 




# 11. Welding -specific Physical AI 질문

조선소 용접 휴머노이드 관점에서는 "로봇이 용접 토치를 들 수 있나?" 보다 훨씬 깊게 들어가야합니다. 

용접은 단순 trajectory following이 아닙니다. 
**arc, heat, weld pool, gap variation, torch angle, travel speed, wire feed, shielding gas, spatter distortion, defect formation**이 얽힌 물리 프로세스입니다. 


