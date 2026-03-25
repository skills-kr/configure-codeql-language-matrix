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
