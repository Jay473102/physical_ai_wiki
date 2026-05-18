---
type: schema
domain: persona-ai-research
created: 2026-05-17
tags:
  - persona-ai
  - llm-wiki
  - obsidian
---

# Persona AI Wiki Schema

이 폴더는 `wiki.md`의 LLM Wiki 패턴을 Persona AI 사전 조사에 맞게 구현한 것이다. LLM은 이 `wiki/` 계층을 유지보수하고, `raw/` 계층은 출처 원본/레지스트리로 취급해 임의로 고치지 않는다.

## Directory Roles

- `raw/persona-ai/sources/`: 원문 출처, URL, 캡처/클리핑 메모. source of truth.
- `wiki/persona-ai/`: LLM이 유지하는 지식베이스.
- `wiki/persona-ai/entities/`: 회사, 기관, 파트너, 경쟁사.
- `wiki/persona-ai/concepts/`: Physical AI, RaaS, 산업용 휴머노이드 등 개념.
- `wiki/persona-ai/technologies/`: 용접, 그라인딩, 시뮬레이션, 로봇 러닝 등 기술 페이지.
- `wiki/persona-ai/analyses/`: 종합 분석, readiness, 경쟁 비교.
- `wiki/persona-ai/meetings/`: 미팅 준비, 질문, follow-up log.
- `wiki/persona-ai/sources/`: raw source를 읽고 만든 LLM-generated source summary. 원문 대체물이 아니라 wiki 연결용 요약.

## Page Conventions

모든 wiki page는 YAML frontmatter를 가진다.

```yaml
---
type: entity | concept | technology | analysis | meeting | source-summary | index | log | schema
status: seed | active | needs-update
updated: YYYY-MM-DD
tags: []
sources: []
---
```

본문은 아래 순서를 기본으로 한다.

1. `# Title`
2. `## 핵심 요약`
3. `## 근거`
4. `## 연결 문서`
5. `## 검증 필요`

## Evidence Levels

- `high`: 공식 사이트/공식 발표/복수 독립 출처로 확인.
- `medium`: 채용 공고, 산업 매체, 회사 마케팅 자료 기반. 방향성 판단에는 유용하지만 제품 성능 증거는 아님.
- `low`: 간접 언급, 추정, 공개 근거 부족.

## Maintenance Workflow

1. 새 출처를 추가하면 `raw/persona-ai/sources/source_registry.md`에 먼저 기록한다.
2. 관련 entity/concept/technology page를 업데이트한다.
3. `wiki/persona-ai/index.md`에 새 페이지 또는 변경 요약을 반영한다.
4. `wiki/persona-ai/log.md`에 append-only 형식으로 작업을 남긴다.
5. 기존 주장과 충돌하면 해당 페이지의 `검증 필요` 또는 `Contradictions` 섹션에 표시한다.

## Query Workflow

질문에 답할 때는 먼저 `index.md`를 읽고 관련 페이지를 따라간다. 답변이 의미 있는 분석이면 `analyses/` 또는 `meetings/`에 새 페이지로 파일링한다.
