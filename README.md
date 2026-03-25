<header>

# CodeQL 언어 매트릭스 구성하기

_언어 매트릭스를 사용하여 CodeQL 워크플로우를 구성하고 코드 스캐닝 워크플로우를 간소화하는 방법을 배워보세요_

</header>

## 환영합니다

이 실습에서는 구성 파일을 사용하여 CodeQL을 구성하는 방법을 살펴봅니다. 실습 중에 CodeQL 구성 파일에 쿼리 팩을 추가하는 방법과 해당 구성 파일을 참조하도록 워크플로우를 구성하는 방법을 보여드립니다.

- **대상**: 개발자, 보안 엔지니어, 오픈 소스 메인테이너.
- **배울 내용**: 언어 매트릭스를 사용하여 워크플로우를 구성하는 방법을 알려드립니다. 또한 컴파일 언어를 위한 autobuild 액션도 다룹니다. 이를 통해 저장소의 모든 언어를 포괄하는 단일 코드 스캐닝 워크플로우를 만들 수 있습니다.
- **만들 것**: 프로젝트의 특정 요구에 맞게 튜닝된 안전한 소프트웨어 개발 파이프라인.
- **사전 요구사항**: 워크플로우에서 컨텍스트와 표현식이 어떻게 작동하는지에 대한 지식. 자세한 내용은 [GitHub Actions 문서](https://docs.github.com/en/actions)를 참조하세요.
- **소요 시간**: 이 실습은 2단계로 구성되며 30분 이내에 완료할 수 있습니다.

## 이 실습을 시작하는 방법

[![start-course](https://user-images.githubusercontent.com/1221423/235727646-4a590299-ffe5-480d-8cd5-8194ea184546.svg)](https://github.com/new?template_owner=skills-kr&template_name=configure-codeql-language-matrix&owner=%40me&name=skills-configure-codeql-language-matrix&description=GitHub+Skills:+Configure+Codeql+Language+Matrix&visibility=public)

1. **Start course**를 마우스 오른쪽 클릭하고 새 탭에서 링크를 엽니다.
2. 새 탭에서 대부분의 프롬프트가 자동으로 채워집니다.
    - 소유자(owner)는 개인 계정 또는 저장소를 호스팅할 조직을 선택하세요.
    - 공개 저장소로 만드는 것을 권장합니다. 비공개 저장소는 [Actions 사용 시간을 소모](https://docs.github.com/en/billing/managing-billing-for-github-actions/about-billing-for-github-actions)합니다.
    - 아래로 스크롤하여 양식 하단의 **Create repository** 버튼을 클릭합니다.
3. 새 저장소가 생성된 후, 약 20초 기다린 다음 페이지를 새로고침합니다. 새 저장소의 README에 있는 단계별 지침을 따르세요.

> **참고**: 이 실습은 [skills/configure-codeql-language-matrix](https://github.com/skills/configure-codeql-language-matrix)를 기반으로 한글화하고, [🏆 GitHub Skills Workshop Dashboard](https://github-skills.studydev.com)와 연계되어 있습니다.

<footer>

---

도움 받기: [토론 게시판에 글 올리기](https://github.com/orgs/skills/discussions/categories/configuring-codeql) &bull; [GitHub 상태 페이지 확인](https://www.githubstatus.com/)

&copy; 2024 GitHub &bull; [Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/code_of_conduct.md) &bull; [MIT License](https://gh.io/mit)

</footer>
