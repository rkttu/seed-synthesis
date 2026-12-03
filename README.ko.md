# Seed Synthesis

[English](README.md)

Seed Synthesis는 신규 아이디어, 레거시 자료 또는 둘을 함께 분석해 검토 가능한 [Spec Kit](https://github.github.com/spec-kit/) 시드 문서를 만드는 [Agent Skill](https://agentskills.io/specification)입니다. 요구사항과 근거를 연결하고 충돌과 결정을 기록하며, 승인한 기능별로 Spec Kit에 전달할 프롬프트를 작성합니다.

## 빠른 설치

작업할 프로젝트의 루트에서 이 저장소를 상위 폴더에 한 번 복제하세요. 이미 복제해 두었다면 해당 경로를 사용하세요.

```text
git clone --depth 1 https://github.com/rkttu/seed-synthesis.git ../seed-synthesis-source
```

| 에이전트 | 프로젝트 내 복사 대상 경로 | 에이전트 채팅에서 호출 | Spec Kit 통합 키 |
| --- | --- | --- | --- |
| [Codex](docs/platforms/codex.md) | `.agents/skills` | `$seed-synthesis` | `codex` |
| [Claude Code](docs/platforms/claude-code.md) | `.claude/skills` | `/seed-synthesis` | `claude` |
| [GitHub Copilot](docs/platforms/github-copilot.md) | `.github/skills` | `Use the /seed-synthesis skill to …` | `copilot` |

아래 첫 줄에 사용하는 에이전트의 경로를 넣으세요. 예시는 Codex 기준이며, 스킬과 템플릿, 참조 문서를 함께 복사합니다.

**PowerShell**

```powershell
$skillDir = '.agents/skills'
if (Test-Path -LiteralPath "$skillDir/seed-synthesis") { throw '기존 스킬을 확인한 뒤 교체하세요.' }
New-Item -ItemType Directory -Force -Path $skillDir | Out-Null
Copy-Item -Recurse -LiteralPath '../seed-synthesis-source/skills/seed-synthesis' -Destination "$skillDir/seed-synthesis"
```

**Bash 또는 Zsh**

```bash
skill_dir='.agents/skills'
if [ -e "$skill_dir/seed-synthesis" ]; then
  echo '기존 스킬을 확인한 뒤 교체하세요.'
else
  mkdir -p "$skill_dir" && cp -R ../seed-synthesis-source/skills/seed-synthesis "$skill_dir/seed-synthesis"
fi
```

에이전트에서 프로젝트를 여세요. 스킬이 나타나지 않으면 세션을 다시 시작하세요. Claude Code에서는 `/skills`, Copilot CLI에서는 `/skills reload`와 `/skills list`로 확인할 수 있습니다. [Microsoft 365 Copilot](docs/platforms/microsoft-365-copilot.md)과 [Copilot Studio](docs/platforms/copilot-studio.md)는 실험적 ZIP 업로드를 사용합니다.

## 실행 및 Spec Kit 인계

에이전트 채팅에서 아래처럼 구체적인 상황과 함께 스킬을 호출하세요.

> seed-synthesis로 회의실 예약 파일럿의 Spec Kit 시드를 작성해 줘. 직원은 사용하지 않을 회의실을 반납할 수 있어야 하고 담당자는 반납된 회의실을 빠르게 확인해야 해. 파일럿 범위에 가장 큰 영향을 주는 질문부터 시작해 줘.

Brownfield나 Hybrid 프로젝트에서는 읽어도 되는 자료를 지정하고, 민감한 내용은 제거한 사본을 제공하세요. 기본 산출물 경로는 `seeds/<프로젝트-slug>/`입니다. 파일 쓰기가 어려운 환경에서는 각 문서의 내용을 채팅에서 Markdown 섹션으로 받습니다. Spec Kit 설치는 명세 인계 시점에 필요합니다.

인계할 때는 [위 통합 키로 Spec Kit 프로젝트를 초기화](https://github.github.com/spec-kit/installation.html)하거나 기존 프로젝트를 사용하세요. 시드 개정본과 인계할 기능 하나를 검토하고 승인하세요. 승인된 프롬프트를 Codex에서는 `$speckit-specify`, Claude Code와 GitHub Copilot의 기본 스킬 구성에서는 `/speckit-specify`에 전달하세요. 신규 Codex 프로젝트에서 스킬 구성을 지정하려면 `--integration-options=--skills`를 사용하세요. [회의실 예약 검증 절차](docs/validation.md#room-booking-smoke-test)에서 전 과정을 재현할 수 있습니다.

## 산출물과 검토 방식

- **Greenfield**는 아이디어와 인터뷰, **Brownfield**는 기존 자료와 현재 동작, **Hybrid**는 현재 동작과 변경 요청에서 출발합니다.
- AS-IS 근거와 TO-BE 요구사항을 구분하고, 용어와 업무 규칙, 출처, 충돌, 결정, 자료 반영 범위, 미해결 질문을 연결합니다.
- 기능별로 차단, 검토 가능, 인계 준비 상태를 표시합니다. 근거와 인수 조건을 검토하고 사용자가 기능 범위와 개정본을 승인하면 인계 준비 상태가 됩니다. 남은 질문은 그대로 기록합니다.
- 인계 가능한 기능마다 Spec Kit Specify에 붙여넣을 프롬프트를 제공합니다. 시드 합성 중에는 원천 자료와 애플리케이션 코드를 읽기 전용으로 다룹니다.

[Hybrid 예제](examples/hybrid-room-booking/README.md)와 [입력 자료 처리 가이드](skills/seed-synthesis/references/source-handling.md)를 참고하세요.

## 검증과 기여

Python 3.10 이상에서 `python scripts/verify.py`를 실행하면 패키지 구조, 내부 링크, 평가 입력, 예제 추적성, Microsoft 업로드 ZIP을 오프라인에서 확인합니다. 에이전트 동작 검증 절차는 [평가 가이드](skills/seed-synthesis/evals/README.md), 실제 수행한 검증은 [검증 현황](docs/validation.md)에 있습니다. 평가 자료와 변경 사항을 추가할 때는 [기여 가이드](CONTRIBUTING.md)를 참고하세요.

[MIT 라이선스](LICENSE)를 적용합니다. 독립적으로 관리하는 커뮤니티 프로젝트입니다.
