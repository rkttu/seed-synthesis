# Seed Synthesis

[English](README.md)

Seed Synthesis는 신규 아이디어, 레거시 자료 또는 둘을 함께 분석해 검토 가능한 [Spec Kit](https://github.github.com/spec-kit/) 시드 문서를 만드는 [Agent Skill](https://agentskills.io/specification)입니다. 요구사항과 근거를 연결하고 충돌과 결정을 기록하며, 승인한 기능별로 Spec Kit에 전달할 프롬프트를 작성합니다.

## 설치 및 실행

이 저장소를 복제하거나 소스를 내려받으세요. `skills/seed-synthesis` 디렉터리 전체를 **작업할 프로젝트**의 아래 경로에 복사하세요. 마지막 디렉터리 이름은 `seed-synthesis`로 유지하세요. 이미 설치했다면 교체 전에 로컬 변경 내용을 확인하세요.

| 지원 등급 | 플랫폼 | 프로젝트 설치 경로 또는 가이드 | 직접 호출 |
| --- | --- | --- | --- |
| 1차 | Codex | [`.agents/skills/seed-synthesis`](docs/platforms/codex.md) | `$seed-synthesis` |
| 1차 | Claude Code | [`.claude/skills/seed-synthesis`](docs/platforms/claude-code.md) | `/seed-synthesis` |
| 1차 | GitHub Copilot | [`.github/skills/seed-synthesis`](docs/platforms/github-copilot.md) | Copilot CLI에서 `/seed-synthesis` |
| 2차 | Microsoft 365 Copilot | [Copilot Chat 및 Agent Builder용 실험적 ZIP](docs/platforms/microsoft-365-copilot.md) | 설치한 스킬을 선택하거나 에이전트에서 테스트 |
| 2차 | Microsoft Copilot Studio | [Microsoft Copilot 하네스용 실험적 ZIP](docs/platforms/copilot-studio.md) | 에이전트 미리 보기에서 테스트 |

실행 중인 에이전트가 스킬을 찾지 못하면 세션을 다시 시작하세요. 아래처럼 구체적인 상황과 함께 스킬을 호출하세요.

> seed-synthesis로 회의실 예약 파일럿의 Spec Kit 시드를 작성해 줘. 직원은 사용하지 않을 회의실을 반납할 수 있어야 하고 담당자는 반납된 회의실을 빠르게 확인해야 해. 파일럿 범위에 가장 큰 영향을 주는 질문부터 시작해 줘.

Brownfield나 Hybrid 프로젝트에서는 읽어도 되는 자료를 지정하고, 민감한 내용은 제거한 사본을 제공하세요. 기본 산출물 경로는 `seeds/<프로젝트-slug>/`입니다. 파일 쓰기가 어려운 환경에서는 각 문서의 내용을 채팅에서 Markdown 섹션으로 받습니다. Spec Kit 설치는 명세 인계 시점에 필요합니다.

## 산출물과 검토 방식

- **Greenfield**는 아이디어와 인터뷰, **Brownfield**는 기존 자료와 현재 동작, **Hybrid**는 현재 동작과 변경 요청에서 출발합니다.
- AS-IS 근거와 TO-BE 요구사항을 구분하고, 용어와 업무 규칙, 출처, 충돌, 결정, 자료 반영 범위, 미해결 질문을 연결합니다.
- 기능별로 차단, 검토 가능, 인계 준비 상태를 표시합니다. 근거와 인수 조건을 검토하고 사용자가 기능 범위와 개정본을 승인하면 인계 준비 상태가 됩니다. 남은 질문은 그대로 기록합니다.
- 인계 가능한 기능마다 Spec Kit Specify에 붙여넣을 프롬프트를 제공합니다. 시드 합성 중에는 원천 자료와 애플리케이션 코드를 읽기 전용으로 다룹니다.

[Hybrid 예제](examples/hybrid-room-booking/README.md)와 [입력 자료 처리 가이드](skills/seed-synthesis/references/source-handling.md)를 참고하세요.

## 검증과 기여

Python 3.10 이상에서 `python scripts/verify.py`를 실행하면 패키지 구조, 내부 링크, 평가 입력, 예제 추적성, Microsoft 업로드 ZIP을 오프라인에서 확인합니다. 에이전트 동작 검증 절차는 [평가 가이드](skills/seed-synthesis/evals/README.md), 실제 수행한 검증은 [검증 현황](docs/validation.md)에 있습니다. 평가 자료와 변경 사항을 추가할 때는 [기여 가이드](CONTRIBUTING.md)를 참고하세요.

[MIT 라이선스](LICENSE)를 적용합니다. 독립적으로 관리하는 커뮤니티 프로젝트입니다.
