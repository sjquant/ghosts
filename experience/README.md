# Echo와 경험 도구

Obsidian을 지식의 원본으로 관리하고 메타묭이 수집과 검증을 담당한다.
Echo는 매번 Obsidian 원본에서 판단을 읽어 최종 검토에 적용한다. 사용자 확정 여부는
루트 목차에서 확인한다. 사용자 확정만으로 평가 통과를 판단하지 않는다.
Harvest와 Curate는 설치 가능한 스킬에서 제거했다. 수집 도구, 데이터 계약,
템플릿과 평가 자산은 독립적으로 보존한다.

## Echo 설치

```sh
npx @solaqua/skul@latest add --global sjquant/ghosts experience --include skills/echo
```

또는 다음과 같이 연결한다.

```sh
ln -s "$(pwd)/experience/skills/echo" ~/.agents/skills/ghosts:echo
```

설치와 별개로 기존 예약 작업과 설치본은 사용자가 관리한다. 이 저장소 변경은
전역 설치본, 외부 예약 작업, Obsidian 설정을 수정하지 않는다.

## 수집과 검증

Python 3.10+ 표준 라이브러리 도구는 소스를 수집하고 Markdown 형식을 검증한다.
LLM을 호출하거나 원칙의 타당성을 판정하지 않는다. 메타묭이 독립된 사용자 판단,
반례, 출처와 적용 범위를 검증하고 Obsidian 원본을 관리한다. 원칙과 비공개 근거는
Obsidian에서 구분해 관리하며 Echo 설치에는 사용자 지식을 복제하지 않는다.

1. [설정 예시](assets/config.example.json)를 `<vault>/agent-notes/config.json`,
   `<vault>/.experience.json` 또는 개인 설정 경로에 복사한다.
2. `vault`와 대상 `library`를 지정한다. 외부 설정이나 여러 보관함이 있으면
   `EXPERIENCE_CONFIG` 또는 `--config`로 경로를 명시한다. 도구는 단일 등록
   Obsidian 보관함의 설정을 자동으로 찾는다.
3. GitHub를 사용하면 로그인과 허용 저장소를 설정하고 `gh auth login`으로 인증한다.
   설정에 토큰을 저장하지 않는다.

```sh
python3 experience/scripts/experience.py collect --days 7 > /tmp/packet.json
python3 experience/scripts/experience.py save --packet /tmp/packet.json --decisions /tmp/decisions.json --dry-run
python3 experience/scripts/experience.py validate /path/to/vault/inbox /path/to/library
```

실제 저장은 검토된 decisions를 사용해 `--dry-run` 없이 실행한다. 공유 보관함의
작업은 직렬화한다. 실패한 소스와 읽지 않은 레코드를 성공이나 빈 결과로 처리하지
않는다. 기존 `.harvest-state.json`과 잠금 파일 이름은 유지해 체크포인트를 보존한다.
[후보 계약](references/candidate-contract.md), [소스 지원](references/sources.md),
[후보 템플릿](templates/candidate.md), [원칙 템플릿](templates/knowledge.md),
[목차 템플릿](templates/INDEX.md)을 재사용할 수 있다.

## Echo 적용

독립된 결과를 만든 뒤 최종 검토에서 한 번 사용한다. 명시적 요청에는 언제든 응한다.
환경변수 설정 없이 등록 보관함에서 `agent-notes/principles/INDEX.md`를 찾는다.
일치하는 보관함이 하나면 자동 선택하고, 여러 개면 사용자에게 한 번 선택을 받는다.
검증된 경로만 기기별 사용자 설정 `$XDG_CONFIG_HOME/ghosts/echo/source.json`
(미설정 시 `~/.config/ghosts/echo/source.json`)에 기억한다. 다른 기기에서는 다시
자동 탐색한다. 설정에는 `principles_directory`만 저장하고 원칙 본문은 복제하지 않는다.

매번 저장된 위치와 실제 원본을 다시 확인한다. 저장된 경로가 사라지면 이를 알리고
등록 보관함에서 다시 찾는다. 원칙 위치를 못 찾으면 대화 가능한 사용자에게 보관함이나 디렉터리를 물어 확인한다.
무인 실행에서는 질문을 반복하거나 대기하지 않고 미확인 상태를 보고한다.
설정 파일이 손상되거나 접근할 수 없으면 덮어쓰지 않는다.
명시적 경로나 `ECHO_LIBRARY`는 해당 호출의 선택을 바꾸는 선택사항이며, 사용자가
기억을 요청하지 않으면 기본 설정을 바꾸지 않는다. 개인 경로는 저장소에 넣지 않는다.

매번 원본 `INDEX.md` → 해당 분야 목차 → 관련 원칙을 읽는다. `scope`가 `repository`이면 해당
저장소에만 적용한다. `candidate_ids`는 근거 추적에만 쓴다. 원본 선택이 모호하거나 접근에 실패하면
문제를 보고하고 본 작업을 계속하며 번들·기억·다른 설치본으로 대체하지 않는다.
중복된 번들 라이브러리는 제거했다. 원칙은 선택한 Obsidian 원본에만 있다.
Obsidian은 읽기 전용이다.

## 평가

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s experience/tests -v
python3 evals/skills.py prepare echo /tmp/echo-trial
```

기존 수집·검증 사례와 반례는 [보존된 평가 입력](../evals/retired/experience.yaml)에
있다. 활성 스킬 목록과 분리했으며 외부 수집·검증 스킬에 `--cases-file`과
`--skill-dir`을 명시해 재사용할 수 있다. 평가 실행 성공만으로 행동 통과를
판정하지 않고 응답, 읽기 기록, 부작용과 각 기준을 함께 검토한다.
