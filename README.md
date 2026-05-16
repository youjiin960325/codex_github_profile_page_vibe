# GitHub Pages 개발자 포트폴리오 (v1)

정적 `HTML/CSS/JS`로 구성된 원페이지 개발자 포트폴리오입니다.

## 파일 구성

- `index.html`: Hero / About / Skills / Projects / Contact 섹션
- `styles.css`: 디자인 토큰, 반응형 레이아웃, 컴포넌트 스타일
- `script.js`: 섹션 스크롤 활성화, 모바일 메뉴 토글, footer 연도 자동 업데이트

## GitHub Pages 배포 방법

1. 이 저장소를 GitHub에 푸시합니다.
2. GitHub 저장소에서 `Settings` > `Pages`로 이동합니다.
3. `Build and deployment`에서 `Source`를 `Deploy from a branch`로 선택합니다.
4. Branch를 `main`(또는 배포 브랜치), Folder를 `/ (root)`로 선택 후 저장합니다.
5. 잠시 후 표시되는 Pages URL로 접속해 사이트를 확인합니다.

## 콘텐츠 수정 가이드

### 1) 기본 소개 수정

- `index.html`의 Hero/About 텍스트를 본인 소개로 바꿉니다.
- `Your Name`, `yourname@example.com` 등 플레이스홀더를 실제 값으로 변경합니다.

### 2) 프로젝트 카드 수정

- `index.html`의 `#projects` 섹션 안 `article.project-card` 블록을 수정합니다.
- 각 카드에서 아래를 업데이트하세요.
  - 프로젝트명
  - 프로젝트 설명
  - 기술 스택(`Tech:` 라인)
  - `GitHub` / `Demo` 링크

### 3) 연락처 링크 수정

- `#contact` 섹션의 이메일, GitHub, LinkedIn URL을 실제 주소로 교체합니다.

## 로컬 확인 팁

- VS Code Live Server 또는 간단한 정적 서버로 실행해 반응형/앵커 이동을 점검하세요.
- 모바일 폭(개발자 도구)에서 메뉴 토글 동작을 꼭 확인하세요.
