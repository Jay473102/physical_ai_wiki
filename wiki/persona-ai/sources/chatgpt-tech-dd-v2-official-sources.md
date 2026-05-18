---
type: source-summary
status: active
updated: 2026-05-17
tags:
  - source-summary
  - chatgpt
  - official-sources
  - due-diligence
source_file: raw/persona-ai/sources/chatgpt/PersonaAI_NASA_Humanoid_Tech_DD_v2_official_sources.pptx
---

# ChatGPT Source Summary: Tech DD v2 Official Sources

## 핵심 요약

이 PPT는 Persona AI를 공식 출처와 NASA/JSC 자료 중심으로 DD하는 형식이다. 가장 중요한 메시지는 "NASA/JSC hardware·hand·control 경험과 IHMC locomotion 경험은 강력하지만, Persona 현재 상용 성능은 별도로 검증해야 한다"는 것이다.

## 주요 근거 프레임

- 확인됨: Persona는 NASA robotic hand IP 상용화, industrial humanoid platform, NASA history를 공식적으로 주장한다.
- 확인됨: HD Hyundai MOU는 shipyard welding humanoid, 2026년 말 prototype, 2027년 field/commercial testing 계획을 공개했다.
- 확인됨으로 제시됨: POSCO 관련 자료는 NASA hand, multi-axis tactile sensing, adaptive force/position control, RFM 기반 AI control을 언급한다고 정리되어 있다.
- 미확인: Persona 자체 peer-reviewed 논문, welding NDT pass rate, MTBF, autonomy ratio는 공개 확인되지 않는다.
- 주의: Persona 공식 렌더와 이미지 자료는 실가동 증거가 아니라 concept/development goal로 해석해야 한다.

## 기술별 DD 포인트

| 작업 | 도움이 되는 heritage | 여전히 필요한 검증 |
|---|---|---|
| 용접 | dexterous hand, torch handling, force/compliance, whole-body stability | NDT/X-ray pass rate, bead geometry, seam tracking error, WPS compliance |
| 그라인딩 | force/tactile feedback, impedance control, tool reaction force 흡수 | force tracking under vibration, surface roughness, removal rate, tool wear, dust/spark protection |
| 철강 코일/벨트 | tactile sensing, adaptive force/position control, 중량물 주변 협업 | crane coordination, safety interlock, autonomy ratio, near-miss logging |
| 검사/remote survey | mobile manipulation, sensor payload, remote operation heritage | ABS acceptance protocol, localization accuracy, defect confidence, audit trail |

## Source Handling Note

이 PPT는 "공식 출처 기반 DD" 형식이지만, 원본 출처 자체가 아니라 ChatGPT가 만든 2차 정리물이다. 따라서 POSCO, Under Armour, SSE 등 기존 source registry에 없는 항목은 별도 원문을 추가하기 전까지 `needs-verification`으로 취급한다.

## Wiki 반영

- [[nasa-jsc-humanoid-heritage]]
- [[series-elastic-actuation]]
- [[dexterous-hand-tool-use]]
- [[humanoid-welding]]
- [[grinding-surface-treatment]]
- [[inspection-certification-data]]
- [[persona-ai-meeting-questions]]

