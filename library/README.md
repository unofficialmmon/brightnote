# 기술 Skill 보관소

[기본 역할](../README.md)과 별개인 **67개 기술 자료**다. 기술 스택에 맞는 것만 골라 읽는다. 이 폴더 전체를 자동으로 호스트에 등록하지 않는다. 소스의 설치 예시나 도구 권한 표기는 실행 허가가 아니다.

## 지금 하려는 일로 좁히기

먼저 바꾸는 파일과 실제 호출부, 빌드 설정에서 기술과 버전을 확인한다. 아래 표는 전부 읽을 목록이 아니다. 같은 프로젝트에서도 무엇을 바꾸는지에 따라 필요한 자료가 달라진다.

| 어떤 판단이 필요한가 | 먼저 볼 자료 |
|---|---|
| 기존 도구로 충분할까, 다른 라이브러리를 쓸까? | [기술 조사·선정](../skills/research/SKILL.md)으로 필요한 동작과 버전별 지원을 비교한다. 이 목록에 있거나 추천 결과에 나온다는 이유로 채택하지 않는다. |
| 버전을 올리거나 데이터를 옮길 때 무엇을 먼저 바꿀까? | [전환 계획](../skills/change-plan/SKILL.md)에서 공존할 버전, 데이터 대조와 복구 조건을 정한다. 개별 도구의 명령이나 DB 기능만으로 전환 가능 여부를 판단하지 않는다. |
| 접수 기록은 있는데 결과가 없다 | [운영 진단](../skills/debugging/SKILL.md)에서 작업별 로그와 처리 시도, 최종 결과를 대조한다. 그다음 확인이 필요한 구간에 맞춰 기술 자료를 찾는다. |
| HTTP 응답을 바꾸면 이전 앱이 깨질까? | 필드·빈 값·정렬·재시도는 [api-contract](api-contract/SKILL.md). 자동 생성된 클라이언트를 어디서 고칠지는 [generated-code](generated-code/SKILL.md) |
| 요청을 다시 보내거나 동시에 처리해도 될까? | 먼저 [데이터 정합성](../skills/data-integrity/SKILL.md)에서 중복 적용과 자원 경쟁을 구분한다. HTTP 계약·DB·Redis 자료는 실제로 사용하는 경로만 대조한다. |
| 매퍼 조건이 SQL에서 빠진다 | Mapper XML의 `<if>`·`<where>`는 [mybatis](mybatis/SKILL.md). Java·Kotlin의 `DynamicSqlSupport` 기반 쿼리는 [mybatis-dynamic-sql](mybatis-dynamic-sql/SKILL.md). 매퍼를 다시 만들면 변경이 사라질 때는 [mybatis-generator](mybatis-generator/SKILL.md) |
| 페이지나 API가 느린데 어느 구간이 문제일까? | [성능 분석](../skills/performance/SKILL.md)으로 같은 요청의 대기·실행·전송·표시 시간을 대조한다. 병목에 맞는 기술 자료만 고른다. |
| 실행된 SQL이 느리다 | 실행 계획과 인덱스는 DB에 맞춰 [mariadb-query-optimization](mariadb-query-optimization/SKILL.md) 또는 [supabase-postgres-best-practices](supabase-postgres-best-practices/SKILL.md). MariaDB 고유 기능은 [mariadb-features](mariadb-features/SKILL.md) |
| Spring 애플리케이션 동작이 달라졌다 | 기동·프로필·자동 설정은 [spring-boot](spring-boot/SKILL.md), 인증·인가 필터는 [spring-security](spring-security/SKILL.md). 일괄 처리의 재시작은 [spring-batch](spring-batch/SKILL.md), 예약 실행은 [spring-quartz](spring-quartz/SKILL.md) |
| 이 규칙을 어느 모듈에 둘까? | [업무 규칙과 모듈 경계](../skills/architecture/SKILL.md)에서 책임과 의존 방향을 정한다. 특정 언어나 프레임워크의 구현 예시는 그 프로젝트에 맞을 때만 본다. |
| JVM 코드를 작성하거나 검사한다 | 수기 코드는 [java-style](java-style/SKILL.md) 또는 [kotlin-patterns](kotlin-patterns/SKILL.md), 계층 의존성 검사는 [archunit](archunit/SKILL.md). 엔티티 관계는 [jpa-patterns](jpa-patterns/SKILL.md), 빌드·의존성 해석은 [maven-build](maven-build/SKILL.md) |
| 데이터를 조회하거나 캐시한다 | Prisma 모델 조회는 [prisma-client-api](prisma-client-api/SKILL.md). Redis 키·자료구조는 [redis-core](redis-core/SKILL.md), 연결 풀·타임아웃은 [redis-connections](redis-connections/SKILL.md) |
| Node.js 서버나 빌드를 다룬다 | 서버 공통 패턴은 [nodejs-backend-patterns](nodejs-backend-patterns/SKILL.md), 프레임워크별로 [fastify-best-practices](fastify-best-practices/SKILL.md) 또는 [nestjs-best-practices](nestjs-best-practices/SKILL.md). 의존성은 [pnpm](pnpm/SKILL.md), 모노레포 작업 순서는 [turborepo](turborepo/SKILL.md) |
| 좁은 화면에서 목록이 잘린다 | [화면 설계](../skills/ui-benchmark/SKILL.md)에서 꼭 함께 읽을 값을 정한다. [실사용 QA](../skills/user-qa/SKILL.md)에서는 같은 내용으로 화면 폭을 바꿔도 구별되는지 확인한다. |
| React 웹에서 저장했는데 복귀하면 이전 값이 보인다 | `@tanstack/react-query` v5라면 [tanstack-query](tanstack-query/SKILL.md)에서 키와 데이터 형태, 무효화 범위, 편집기가 닫힌 뒤의 처리 순서를 대조한다. Expo 앱은 [expo-data-fetching](expo-data-fetching/SKILL.md)을 먼저 본다. |
| 웹 UI를 구성하거나 최적화한다 | 컴포넌트 합성은 [vercel-composition-patterns](vercel-composition-patterns/SKILL.md), React·Next.js 성능은 [vercel-react-best-practices](vercel-react-best-practices/SKILL.md). 컴포넌트 선택·문서화는 각각 [shadcn](shadcn/SKILL.md), [storybook](storybook/SKILL.md) |
| 무엇을 실제로 연결하고 어디에 대역을 쓸까? | 먼저 [테스트 설계](../skills/regression-proof/SKILL.md)에서 검증할 동작과 실제로 거쳐야 할 경계를 정한다. 실행 방법은 프로젝트가 쓰는 도구의 자료만 확인한다. |
| 웹에서 키보드로 조작하거나 결과를 읽을 수 있을까? | [웹 접근성](../skills/web-accessibility/SKILL.md)에서 포커스·이름·상태와 실제 조작을 확인한다. React Native·Expo 앱을 점검할 때는 아래의 앱 전용 자료를 본다. |
| 웹 화면을 빌드하거나 시험한다 | 빌드·플러그인은 [vite](vite/SKILL.md), 테스트 실행기는 [vitest](vitest/SKILL.md). React 컴포넌트는 [react-testing](react-testing/SKILL.md), 브라우저 조작은 허용된 환경에서 [playwright-cli](playwright-cli/SKILL.md) |
| 모바일 웹이나 지역별 화면을 다룬다 | 브라우저·PWA 터치 동작은 [mobile-native](mobile-native/SKILL.md). 다국어 표기는 [i18next](i18next/SKILL.md), 카카오 지도 SDK는 [kakao-maps](kakao-maps/SKILL.md) |
| React Native 앱을 점검한다 | 모바일 접근성은 [accessibility-react-native](accessibility-react-native/SKILL.md), 성능은 [react-native-best-practices](react-native-best-practices/SKILL.md), 컴포넌트 테스트는 [react-native-testing](react-native-testing/SKILL.md). 일반 웹 접근성 검사의 대체재가 아니다 |
| Expo 앱을 바꾼다 | SDK·환경은 [expo-overview](expo-overview/SKILL.md), 경로는 [expo-router](expo-router/SKILL.md), 데이터 요청은 [expo-data-fetching](expo-data-fetching/SKILL.md). 화면 구성은 [expo-native-ui](expo-native-ui/SKILL.md), 공통 토큰은 [expo-design-system](expo-design-system/SKILL.md), 모션은 [animate-expo](animate-expo/SKILL.md) |
| Android·Compose를 다룬다 | 모듈은 [android-clean-architecture](android-clean-architecture/SKILL.md), 플랫폼 디자인은 [mobile-android-design](mobile-android-design/SKILL.md), 공통 UI는 [compose-multiplatform-patterns](compose-multiplatform-patterns/SKILL.md). 화면 이동은 [navigation-3](navigation-3/SKILL.md), 시스템 바에 가리는 문제는 [edge-to-edge](edge-to-edge/SKILL.md) |
| Compose 화면을 검증한다 | 렌더링 성능은 [jetpack-compose-performance](jetpack-compose-performance/SKILL.md), UI 테스트는 [compose-ui-testing-patterns](compose-ui-testing-patterns/SKILL.md) |
| iOS 앱을 만들거나 시험한다 | 화면 설계는 [mobile-ios-design](mobile-ios-design/SKILL.md), Swift 테스트는 [swift-testing-expert](swift-testing-expert/SKILL.md) |
| Flutter 화면을 만든다 | 레이아웃은 [flutter-build-responsive-layout](flutter-build-responsive-layout/SKILL.md), 경로는 [flutter-setup-declarative-routing](flutter-setup-declarative-routing/SKILL.md), 위젯 검증은 [flutter-add-widget-test](flutter-add-widget-test/SKILL.md) |
| Capacitor로 네이티브 기능을 쓴다 | 공통 설정은 [capacitor-expert](capacitor-expert/SKILL.md), React 훅과 컴포넌트 연동은 [capacitor-react](capacitor-react/SKILL.md) |
| Python·Rust 코드를 다룬다 | 스타일·린트는 [python-code-style](python-code-style/SKILL.md), 타입 힌트는 [python-type-safety](python-type-safety/SKILL.md). Rust 소유권·수명은 [rust-skills](rust-skills/SKILL.md) |
| 문서나 개발 도구를 다룬다 | 설명과 예제의 일관성은 [tech-docs](../skills/tech-docs/SKILL.md), 한국어 표현은 [natural-writing](../skills/natural-writing/SKILL.md). 마크다운 문법은 [markdown](markdown/SKILL.md), 도식은 [mermaid-diagrams](mermaid-diagrams/SKILL.md), Skill 작성은 [skill-creator](skill-creator/SKILL.md). [using-git-worktrees](using-git-worktrees/SKILL.md)는 기존 작업 공간 관리 정책과 별도 승인 범위 안에서만 참고한다 |

## 본문과 제약 함께 읽기

Brightnote 원본 루트에서 실행한다. 다른 프로젝트에서는 `./brightnote` 대신 [PATH에 연결한](../docs/instructions.md#다른-프로젝트에서-기술-자료-찾기) `brightnote`나 확인한 실행 파일의 절대 경로를 쓴다.

```sh
./brightnote find 동적 SQL       # XML과 DSL 후보 비교
./brightnote find Mapper XML    # 변경 지점으로 좁히기
./brightnote show mybatis       # 출처·제약과 원본 본문 확인
./brightnote show vitest references/features-mocking.md   # 본문이 가리키는 파일
```

- `suggest`는 프로젝트 루트의 일부 단서만 본다. 추천이 없어도 `find`에서 ID·분야·업무 표현을 검색할 수 있다. 분야는 `jvm`, `web`, `node`, `data`, `mobile`, `tools`, `languages`다.
- 본문이 목차이고 실제 설명은 딸린 파일에 있는 자료가 많다. 예를 들어 `vitest`·`pnpm`·`vite`는 본문만 읽고 판단하지 말고, 필요한 주제의 파일을 `show ID FILE`로 이어 읽는다. `vitest`는 5.x 베타 기준이므로 4.x 프로젝트에서 주의하도록 Brightnote가 제약을 덧붙였다.
- `suggest`나 `find`에 `[조건부]` 또는 `[제약 있음]`이 보이면 적용 전에 `show ID`로 내용을 확인한다. 예를 들어 React 테스트의 JSDOM 결과는 색 대비를 증명하지 않는다. `react-testing`이 참조하는 ECC의 `accessibility`는 보관하지 않았다. Brightnote의 `web-accessibility`는 그 원본이 아니다. Swift 예제의 `.timeLimit(.seconds(10))`은 Swift 6.2.1에서 타입 검사를 통과하지 못했다.
- `react-testing`의 Provider Wrapping 예제는 자식만 `rerender`하면 Provider가 사라진다. `./brightnote show react-testing`의 제약과 [wrapper 예제](tanstack-query/SKILL.md#회귀-검사에서-유지할-것)를 함께 본다. 앱에서 캐시를 재사용한다면 테스트도 그 설정을 유지한다.
- `shadcn`과 `playwright-cli`에는 호스트가 도구 사용을 사전 허용하는 `allowed-tools`가 있다. `shadcn`에는 동적 셸 명령도 있다. 두 자료는 호스트에 등록하지 말고 [실행 경고](../docs/cli.md#호스트-실행-주의)를 확인한 뒤 원문으로만 읽는다.
- CLI 없이 읽을 때는 [목록](catalog.json)의 해당 ID에서 `conditional`, `limitations`, 출처를 본 뒤 `library/<ID>/SKILL.md`를 읽는다. `summary`는 Brightnote가 붙인 검색용 설명이다. 원본 본문이나 내보낸 폴더에 목록의 제약이 모두 적혀 있지는 않다.
- 표시가 없다고 모든 예제나 링크가 검증된 것은 아니다. 예를 들어 `react-native-best-practices`가 참조하는 `upgrading-react-native`는 이 보관소에 없다. 누락된 내용을 추정하거나 설치하지 않는다. 실제 버전과 맞지 않거나 적용할 자료가 없으면 프로젝트 계약과 해당 버전의 공식 문서를 기준으로 삼는다.

## 가져온 범위

[목록](catalog.json)에서 항목에 별도 `source`가 없는 66개는 아래 보존본이다. `source: brightnote`인 `tanstack-query`는 [외부 자료를 대조해 자체 작성했다](../SOURCES.md#저장-후-화면-복귀와-규칙-검사). 이 항목의 `revision`은 작성판 표시이며 최상위 Veyrix 리비전이 적용되지 않는다. `license_file`은 [NOTICE](tanstack-query/NOTICE)를 가리킨다. `NOASSERTION`은 별도 라이선스를 지정하지 않았다는 뜻이지, 참고한 구현의 MIT 라이선스를 따른다는 뜻이 아니다.

읽기 전용 Veyrix `ad033bccbff0a2425318f98b5bfd321da9a436af`의 `skills/<id>/`를 선택했다. 언어·프레임워크·DB·빌드·검사·개발 도구와 그 플랫폼에 특화된 구현 자료를 대상으로 했다. 키트에 없는 Rust, Expo, React Native, 코드 생성, Mermaid 등도 포함한다. 디자인 취향·일반 업무 절차·오피스 문서 생성기·구형 실행기와 설정은 제외했다. **Veyrix CLI, 활성화 설정, 사용자 프로젝트는 이관하지 않았다.**

보존본의 [목록과 출처](catalog.json)는 각 원본의 `sources/<id>.json`과 `catalog/{skills,additions}.json`에 근거한다. 원본 경로·리비전·라이선스 파일·조건과 알려진 한계를 보존했다. `curated-…` 같은 출처 표기는 커밋이 아니다. 정확한 보관본은 최상위 `revision`과 `skills/<id>`로 식별한다. 출처 레코드에 라이선스 이름이 없던 Playwright, Prisma, shadcn, Supabase, Turborepo는 동봉된 라이선스 본문을 확인했다.

- 861개 파일의 경로와 각 파일의 SHA-256을 원본 레코드와 대조했다. 본문, 참조, 원본의 숨김 파일, 고지와 예제까지 원본 바이트를 유지했다. MIT 55개, Apache-2.0 8개, BSD-3-Clause 3개다. 개별 사용 조건은 각 디렉터리의 라이선스를 따른다.
- 목록의 `sha256`은 디렉터리 내부의 상대 경로를 오름차순으로 정렬하고 각 줄을 `파일 SHA-256 + 공백 두 개 + 상대 경로 + LF`로 만든 UTF-8 바이트의 SHA-256이다. 파일 추가·삭제·이름 변경도 차이로 잡는다. 목록과 파일이 동시에 변조되지 않았음을 보증하는 서명은 아니다.
- `conditional`은 적용 전에 확인할 조건이 있다는 뜻이다. 보존본의 조건부 판정은 유지했다. NestJS는 별도 라이선스 전문 대신 MIT 선언의 근거를 포함한다. React 테스트와 Swift 테스트에는 알려진 예제 제약이 있다. Git 작업 트리 지침은 Orca 사용 원칙과 실행 승인을 대체하지 않는다.
- `capabilities`는 이전 보관소에 기록된 특성이지 완전한 안전성 판정이 아니다. 예제 스크립트, 플러그인, 호스트 전용 설정을 실행하거나 배포하지 않았다. 보존본의 링크 누락과 버전별 제약은 `limitations`를 확인한다.
