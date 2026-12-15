# 기술 Skill 보관소

[기본 역할](../README.md)과 별개인 **66개 기술 자료**다. 기술 스택에 맞는 것만 골라 읽는다. 이 폴더 전체를 자동으로 호스트에 등록하지 않는다. 소스의 설치 예시나 도구 권한 표기는 실행 허가가 아니다.

| 분야 | 개수 | 원본 |
|---|---:|---|
| JVM·Spring (`jvm`) | 12 | [archunit](archunit/SKILL.md), [java-style](java-style/SKILL.md), [jpa-patterns](jpa-patterns/SKILL.md), [kotlin-patterns](kotlin-patterns/SKILL.md), [maven-build](maven-build/SKILL.md), [mybatis](mybatis/SKILL.md), [mybatis-dynamic-sql](mybatis-dynamic-sql/SKILL.md), [mybatis-generator](mybatis-generator/SKILL.md), [spring-batch](spring-batch/SKILL.md), [spring-boot](spring-boot/SKILL.md), [spring-quartz](spring-quartz/SKILL.md), [spring-security](spring-security/SKILL.md) |
| 웹·UI 라이브러리 (`web`) | 10 | [i18next](i18next/SKILL.md), [kakao-maps](kakao-maps/SKILL.md), [mobile-native](mobile-native/SKILL.md), [react-testing](react-testing/SKILL.md), [shadcn](shadcn/SKILL.md), [storybook](storybook/SKILL.md), [vercel-composition-patterns](vercel-composition-patterns/SKILL.md), [vercel-react-best-practices](vercel-react-best-practices/SKILL.md), [vite](vite/SKILL.md), [vitest](vitest/SKILL.md) |
| Node.js·패키지 도구 (`node`) | 5 | [fastify-best-practices](fastify-best-practices/SKILL.md), [nestjs-best-practices](nestjs-best-practices/SKILL.md), [nodejs-backend-patterns](nodejs-backend-patterns/SKILL.md), [pnpm](pnpm/SKILL.md), [turborepo](turborepo/SKILL.md) |
| 데이터베이스·캐시 (`data`) | 6 | [mariadb-features](mariadb-features/SKILL.md), [mariadb-query-optimization](mariadb-query-optimization/SKILL.md), [prisma-client-api](prisma-client-api/SKILL.md), [redis-connections](redis-connections/SKILL.md), [redis-core](redis-core/SKILL.md), [supabase-postgres-best-practices](supabase-postgres-best-practices/SKILL.md) |
| 디바이스·모바일 (`mobile`) | 23 | [accessibility-react-native](accessibility-react-native/SKILL.md), [android-clean-architecture](android-clean-architecture/SKILL.md), [animate-expo](animate-expo/SKILL.md), [capacitor-expert](capacitor-expert/SKILL.md), [capacitor-react](capacitor-react/SKILL.md), [compose-multiplatform-patterns](compose-multiplatform-patterns/SKILL.md), [compose-ui-testing-patterns](compose-ui-testing-patterns/SKILL.md), [edge-to-edge](edge-to-edge/SKILL.md), [expo-data-fetching](expo-data-fetching/SKILL.md), [expo-design-system](expo-design-system/SKILL.md), [expo-native-ui](expo-native-ui/SKILL.md), [expo-overview](expo-overview/SKILL.md), [expo-router](expo-router/SKILL.md), [flutter-add-widget-test](flutter-add-widget-test/SKILL.md), [flutter-build-responsive-layout](flutter-build-responsive-layout/SKILL.md), [flutter-setup-declarative-routing](flutter-setup-declarative-routing/SKILL.md), [jetpack-compose-performance](jetpack-compose-performance/SKILL.md), [mobile-android-design](mobile-android-design/SKILL.md), [mobile-ios-design](mobile-ios-design/SKILL.md), [navigation-3](navigation-3/SKILL.md), [react-native-best-practices](react-native-best-practices/SKILL.md), [react-native-testing](react-native-testing/SKILL.md), [swift-testing-expert](swift-testing-expert/SKILL.md) |
| 개발·문서화 도구 (`tools`) | 7 | [api-contract](api-contract/SKILL.md), [generated-code](generated-code/SKILL.md), [markdown](markdown/SKILL.md), [mermaid-diagrams](mermaid-diagrams/SKILL.md), [playwright-cli](playwright-cli/SKILL.md), [skill-creator](skill-creator/SKILL.md), [using-git-worktrees](using-git-worktrees/SKILL.md) |
| Python·Rust (`languages`) | 3 | [python-code-style](python-code-style/SKILL.md), [python-type-safety](python-type-safety/SKILL.md), [rust-skills](rust-skills/SKILL.md) |

## 가져온 범위

읽기 전용 Veyrix `ad033bccbff0a2425318f98b5bfd321da9a436af`의 `skills/<id>/`를 선택했다. 언어·프레임워크·DB·빌드·검사·개발 도구와 그 플랫폼에 특화된 구현 자료를 대상으로 했다. 키트에 없는 Rust, Expo, React Native, 코드 생성, Mermaid 등도 포함한다. 디자인 취향·일반 업무 절차·오피스 문서 생성기·구형 실행기와 설정은 제외했다. **Veyrix CLI, 활성화 설정, 사용자 프로젝트는 이관하지 않았다.**

[목록과 출처](catalog.json)는 각 원본의 `sources/<id>.json`과 `catalog/{skills,additions}.json`에 근거한다. 원본 경로·리비전·라이선스 파일·조건과 알려진 한계를 보존했다. `curated-…` 같은 출처 표기는 커밋이 아니다. 정확한 보관본은 최상위 `revision`과 `skills/<id>`로 식별한다. 출처 레코드에 라이선스 이름이 없던 Playwright, Prisma, shadcn, Supabase, Turborepo는 동봉된 라이선스 본문을 확인했다.

- 861개 파일의 경로와 각 파일의 SHA-256을 원본 레코드와 대조했다. 본문, 참조, 원본의 숨김 파일, 고지와 예제까지 원본 바이트를 유지했다. MIT 55개, Apache-2.0 8개, BSD-3-Clause 3개다. 개별 사용 조건은 각 디렉터리의 라이선스를 따른다.
- 목록의 `sha256`은 디렉터리 내부의 상대 경로를 오름차순으로 정렬하고 각 줄을 `파일 SHA-256 + 공백 두 개 + 상대 경로 + LF`로 만든 UTF-8 바이트의 SHA-256이다. 파일 추가·삭제·이름 변경도 차이로 잡는다. 목록과 파일이 동시에 변조되지 않았음을 보증하는 서명은 아니다.
- `conditional`은 원본의 조건부 판정이다. NestJS는 별도 라이선스 전문 대신 MIT 선언의 근거를 포함한다. React 테스트와 Swift 테스트에는 알려진 예제 제약이 있다. Git 작업 트리 지침은 Orca 사용 원칙과 실행 승인을 대체하지 않는다.
- `capabilities`는 이전 보관소에 기록된 특성이지 완전한 안전성 판정이 아니다. 예제 스크립트, 플러그인, 호스트 전용 설정을 실행하거나 배포하지 않았다. 보존본의 링크 누락과 버전별 제약은 `limitations`를 확인한다.
