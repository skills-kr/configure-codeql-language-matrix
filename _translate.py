#!/usr/bin/env python3
"""Translate step files for configure-codeql-language-matrix."""
import pathlib

TRANSLATIONS = {}

# 0-welcome.md stays as-is (just a comment <!-- readme -->)

# ── 1-codeql-language-matrix.md ──
TRANSLATIONS[".github/steps/1-codeql-language-matrix.md"] = """\
## 단계 1: CodeQL 워크플로우 파일에 언어 매트릭스 추가하기

_"CodeQL 언어 매트릭스 구성하기"에 오신 것을 환영합니다! :wave:_

## CodeQL 언어 매트릭스

CodeQL 언어 매트릭스를 사용하면 언어 매트릭스로 CodeQL 워크플로우를 구성하여 코드 스캐닝 워크플로우를 간소화할 수 있습니다. 이를 통해 저장소의 모든 언어를 포괄하는 단일 코드 스캐닝 워크플로우를 만들 수 있습니다.

### 코드 스캐닝에서 언어 매트릭스 사용의 중요성

1. **간결성**: CodeQL에서 언어 매트릭스를 사용하면 단일 워크플로우 파일에서 여러 언어를 관리할 수 있어 워크플로우가 간소화됩니다. 이를 통해 각 언어별로 별도의 워크플로우가 필요 없어지며, 코드 스캐닝 프로세스가 더 체계적이고 관리하기 쉬워집니다.
2. **유연성**: 언어 매트릭스는 워크플로우에서 언어를 쉽게 추가하거나 제거할 수 있는 유연성을 제공합니다. 이는 프로젝트의 언어 사용 변경에 빠르게 적응할 수 있음을 의미합니다.
3. **일관성**: 언어 매트릭스를 사용하면 프로젝트에서 사용하는 모든 언어에 걸쳐 일관된 코드 스캐닝을 보장합니다. 이는 코드가 작성된 언어에 관계없이 코드베이스의 품질과 보안을 유지하는 데 도움이 됩니다.

잘 구성된 CodeQL 설정은 안전하고 신뢰할 수 있는 코드베이스를 유지하는 핵심입니다.

### :keyboard: 활동: `codeql.yml` 파일에 언어 매트릭스 구성하기

1. `Code` 탭에서 `.github/workflows` 폴더를 찾습니다.
1. `codeql.yml` 파일에서 `steps` 섹션 위에 다음을 추가합니다:
    ```yaml
    strategy:
      fail-fast: false
      matrix:
        language: [ 'go', 'java-kotlin', 'javascript-typescript', 'python' ]
        # CodeQL supports [ 'c-cpp', 'csharp', 'go', 'java-kotlin', 'javascript-typescript', 'python', 'ruby', 'swift' ]
        # Use only 'java-kotlin' to analyze code written in Java, Kotlin, or both
        # Use only 'javascript-typescript' to analyze code written in JavaScript, TypeScript, or both
        # Learn more about CodeQL language support at https://aka.ms/codeql-docs/language-support

    ```
1. strategy 섹션을 추가한 후 들여쓰기가 올바른지 확인합니다.
1. strategy를 추가했으면 CodeQL이 실제로 언어 매트릭스를 사용하도록 업데이트해야 합니다. CodeQL init 액션에 다음을 추가합니다:
    ```yaml
      with:
        languages: ${{ matrix.language }}
    ```
1. 마지막으로, CodeQL analyze 액션에 언어 매트릭스를 추가해야 합니다. CodeQL analyze 액션에 다음을 추가합니다:
    ```yaml
      with:
        category: ${{ matrix.language }}
    ```
1. 변경 사항을 `main` 브랜치에 직접 커밋합니다.
1. 약 20초 기다린 후 이 페이지(지침을 따르고 있는 페이지)를 새로고침합니다. [GitHub Actions](https://docs.github.com/en/actions)가 자동으로 다음 단계로 업데이트됩니다.
"""

# ── 2-codeql-autobuild.md ──
TRANSLATIONS[".github/steps/2-codeql-autobuild.md"] = """\
## 단계 2: 필요할 때만 autobuild 실행하기

_잘 하셨습니다! :tada: 언어 매트릭스를 사용하도록 워크플로우를 수정했습니다!_

언어 매트릭스를 지정하면 스캔하려는 언어를 확인할 수 있습니다. 이러한 언어 중 하나는 컴파일 언어이며, 현재 워크플로우 설정으로는 올바르게 작동하지 않습니다. autobuild 단계가 포함되어 있고 필요할 때만 실행되도록 해야 합니다.

CodeQL의 Autobuild는 저장소의 모든 컴파일 언어를 자동으로 빌드하려고 시도하는 기능입니다. 저장소의 빌드 시스템을 감지하고 적절한 명령을 실행하여 코드를 컴파일함으로써 CodeQL이 컴파일 언어를 분석할 수 있게 합니다.

기존 CodeQL 워크플로우 파일에서 이것을 시도해 봅시다.

### :keyboard: 활동: `java-kotlin` 언어에 대해 autobuild를 사용하도록 워크플로우 구성하기

1. 저장소에서 `.github/workflows` 디렉토리로 이동합니다.
1. `codeql.yml` 파일을 엽니다.
1. `Initialize CodeQL`과 `Perform CodeQL Analysis` 단계 사이에 autobuild 단계를 추가합니다:
    ```yaml
    - name: Autobuild
      uses: github/codeql-action/autobuild@v3
    ```
1. 단계를 추가한 후 들여쓰기가 올바른지 확인합니다.
1. 이제 autobuild 단계가 필요할 때만 실행되도록 해야 합니다. `Autobuild` 단계에 언어가 `java-kotlin`인지 확인하는 조건부 표현식을 추가합니다.

<details>
  <summary>조건부 추가 후 Autobuild 단계</summary>

```yaml
    - if: ${{ contains(matrix.language, 'java-kotlin') }}
      name: Autobuild
      uses: github/codeql-action/autobuild@v3
```

</details>
    
1. 변경 사항을 `main` 브랜치에 직접 커밋합니다.
1. 약 20초 기다린 후 이 페이지(지침을 따르고 있는 페이지)를 새로고침합니다. [GitHub Actions](https://docs.github.com/en/actions)가 자동으로 다음 단계로 업데이트됩니다.
"""

# ── X-finish.md ──
TRANSLATIONS[".github/steps/X-finish.md"] = """\
## 완료

_축하합니다, 이 실습을 완료했습니다!_

<img src="https://octodex.github.com/images/welcometocat.png" alt=celebrate width=300 align=right>

저장소에서 달성한 모든 작업을 되돌아봅시다:

-   CodeQL 워크플로우에서 언어 매트릭스를 사용하는 방법을 배웠습니다.
-   CodeQL autobuild 액션이 어떻게 작동하는지 배웠습니다.
-   컨텍스트 표현식을 사용하는 방법을 배웠습니다.

### 추가 학습 및 리소스

- [코드 스캐닝 구성](https://docs.github.com/en/code-security/code-scanning/automatically-scanning-your-code-for-vulnerabilities-and-errors/configuring-code-scanning)

### 다음 단계

-   컴파일 언어를 위한 autobuild에 대해 자세히 알아보기: [컴파일 언어를 위한 CodeQL 코드 스캐닝](https://docs.github.com/en/code-security/code-scanning/creating-an-advanced-setup-for-code-scanning/codeql-code-scanning-for-compiled-languages).
-   [이 실습에 대한 의견을 알려주세요](https://github.com/skills/.github/discussions).
-   [다른 GitHub 스킬 배우기](https://github.com/skills).
-   [GitHub 시작하기 문서 읽기](https://docs.github.com/en/get-started).
-   기여할 프로젝트를 찾으려면 [GitHub Explore](https://github.com/explore)를 확인하세요.
"""

def main():
    base = pathlib.Path(__file__).resolve().parent
    for rel_path, content in TRANSLATIONS.items():
        target = base / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(f"  ✅ {rel_path}")

if __name__ == "__main__":
    main()
