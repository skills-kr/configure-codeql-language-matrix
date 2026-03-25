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
