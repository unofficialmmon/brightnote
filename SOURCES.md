# 출처와 선택

기존 역할 16개는 원본에서 판단 방법을 참고하고 문장과 주문 예제를 새로 썼다. 아래 비교 자료를 기본 역할에 그대로 넣지 않았다. 경로와 라이선스는 조사한 커밋을 기준으로 적었다. 인기도나 원본의 평가 결과는 brightnote에서 효과가 있다는 근거로 쓰지 않는다.

[production-quality](skills/production-quality/SKILL.md)는 기능을 구현할 때 별도 요청 없이 사용 흐름의 빈틈까지 보완하려고 이 저장소에서 작성했다. 화면 설계·실사용 확인·회귀 검사 등 기존 역할을 언제 적용할지 정하고 [구현 요청과 대조 사례](evals/README.md#기능-구현-요청의-자동-보완)로 확인했다.

**원본 그대로인 자료는 따로 구분한다.** [기술 Skill 67개](library/README.md) 중 66개는 Veyrix의 고정 커밋에서 선택해 원본·라이선스·부속 파일을 유지했다. 나머지 하나인 [tanstack-query](library/tanstack-query/SKILL.md)는 아래 비교를 바탕으로 Brightnote에서 따로 작성했다. 각각의 경로·리비전·제약은 [기술 자료 목록](library/catalog.json)에 있다. [CLI 비교 출처와 선택 기준](docs/cli.md)도 별도로 기록했다.

**[문서 관리 Skill 2개](docs-skills/README.md)는 별도로 관리한다.** Veyrix용으로 작성한 두 Skill을 Brightnote에 옮긴 뒤 [PR #1](https://github.com/unofficialmmon/brightnote/pull/1)에서 기록 권한, 재편 승인 절차와 문서 검사기를 수정했다. 두 Skill은 MIT 라이선스다. 참고한 자료의 리비전·라이선스와 채택한 판단 기준은 [docs-upkeep의 NOTICE](docs-skills/docs-upkeep/NOTICE)와 [docs-reorg의 NOTICE](docs-skills/docs-reorg/NOTICE)에 있다. 기존 프로젝트에 일률적인 문서 구조나 frontmatter를 요구하지 않는다.

## 시안 비교와 선택

선택형 [mockup-rounds](design-skills/mockup-rounds/SKILL.md)는 관리자 화면의 시안을 여러 회차에 걸쳐 고른 작업 한 건에서 출발했다. 인상과 밀도를 글로만 합의하고 세부 안건을 골랐는데, 나중에 전체 방향을 다시 정하게 됐다. **사례 하나에서 얻은 절차이므로 다른 작업에도 효과가 있다는 근거는 아니다.** 2026-12-17에 아래 원문과 대조했다. 본문과 [평가 입력](evals/README.md#시안-비교와-선택)은 새로 썼다.

- [mattpocock/skills · prototype의 UI 안내](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/prototype/UI.md) · [MIT](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/LICENSE). 색이 아니라 구조가 다른 안을 만들고 여러 안의 일부를 섞어 고르는 방식, 시안을 실제 변경 요청에 연결하지 않는다는 기준을 참고했다. 한 질문에 한 번 답하는 절차라 여러 회차와 임시 선택은 다루지 않는다. 제품 경로에 시안을 넣는 방식, 안의 최대 개수, 별도 브랜치 커밋은 가져오지 않았다.
- [obra/superpowers · brainstorming의 화면 안내](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md) · [MIT](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE). 글보다 보는 편이 이해하기 쉬운 질문만 화면으로 묻는다는 기준을 참고했다. 로컬 서버와 클릭 기록은 요구하지 않는다.
- NN/g의 [반복·병렬 디자인과 경쟁 제품 시험](https://www.nngroup.com/articles/parallel-and-iterative-design/): 서로 다른 안을 먼저 비교하고 장점을 합친 뒤 반복해서 다듬는 순서를 참고했다. 글에 나온 사용성 향상 수치를 이 Skill의 효과로 쓰지 않는다.
- Dow 외, [Parallel Prototyping Leads to Better Design Results, More Divergence, and Increased Self-Efficacy](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010.pdf)(2010): 33명이 웹 배너 광고를 만든 실험이다. 여러 시안을 만든 뒤 의견을 받은 쪽이 하나씩 의견을 받은 쪽보다 결과가 좋았다. 초록과 서론만 읽었다. 관리자 화면이나 AI가 만든 시안에서도 같다는 근거는 아니다.

## 운영 구성 검토

선택형 [operations-review](ops-skills/operations-review/SKILL.md)는 질문에 필요한 운영 조건만 검토한다. 아래에서 판단 기준을 참고했고 본문과 [평가 입력](evals/README.md#운영-구성-검토)은 새로 썼다.

- [AWS · Well-Architected Review](https://github.com/aws/agent-toolkit-for-aws/blob/1c879b7d41e8d1c8153fa92b01d240d8f17084a9/skills/core-skills/aws-well-architected-review/SKILL.md) · [Apache-2.0](https://github.com/aws/agent-toolkit-for-aws/blob/1c879b7d41e8d1c8153fa92b01d240d8f17084a9/LICENSE). 구현 여부를 확인할 수 없는 경우와 실제 미구현, 해당 없음을 구분한다. 전체 항목 조사나 점수 산정은 요구하지 않는다.
- Flux CD의 [gitops-repo-audit](https://github.com/fluxcd/agent-skills/blob/bfacb2947586145ce78a6e4197ebe2105f54489c/skills/gitops-repo-audit/SKILL.md)와 [gitops-cluster-debug](https://github.com/fluxcd/agent-skills/blob/bfacb2947586145ce78a6e4197ebe2105f54489c/skills/gitops-cluster-debug/SKILL.md) · [Apache-2.0](https://github.com/fluxcd/agent-skills/blob/bfacb2947586145ce78a6e4197ebe2105f54489c/LICENSE). 저장소에서 확인할 수 있는 의도와 실행 환경에서만 알 수 있는 상태를 나눈다. 클러스터 접속이나 설정 변경 절차는 가져오지 않았다.

## 배포 결과 판정

선택형 [release-verification](ops-skills/release-verification/SKILL.md)은 배포 도구를 실행하지 않고 제공된 근거로도 반영 범위를 판정할 수 있게 작성했다. 다음 자료에서 판단 기준만 참고했다. 예시와 [평가 입력](evals/README.md#배포-결과-판정)은 새로 썼다.

- [Addy Osmani · shipping-and-launch](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/shipping-and-launch/SKILL.md) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE). 서비스가 준비된 상태와 사용자가 핵심 작업을 마친 상태를 나눈다. 관찰 시간과 오류율 기준은 대상 프로젝트에서 정한다.
- [Garry Tan · land-and-deploy](https://github.com/garrytan/gstack/blob/dd73a71ae594fe65c82af1eef75059d47766714e/land-and-deploy/SKILL.md) · [MIT](https://github.com/garrytan/gstack/blob/dd73a71ae594fe65c82af1eef75059d47766714e/LICENSE). 이전 버전의 정상 응답을 새 배포 성공으로 보지 않는다. 복구를 요청한 결과와 실제 복구도 구분한다. 병합·재배포·복구 실행 절차는 가져오지 않았다.
- [Vercel CLI · Deployment](https://github.com/vercel/vercel/blob/1171826449869b98c484b5932583f70cace3f924/skills/vercel-cli/references/deployment.md) · [Apache-2.0](https://github.com/vercel/vercel/blob/1171826449869b98c484b5932583f70cace3f924/LICENSE). 검증한 산출물과 실제 이용 경로가 가리키는 대상을 연결한다. 특정 플랫폼의 URL이나 명령을 필수 조건으로 두지 않는다.

## 오류 재현과 원인 추적

[debugging](skills/debugging/SKILL.md)은 정상과 실패가 갈리는 조건을 찾는 방법을 참고했다. 원인 조사만 요청한 경우에는 파일을 바꾸지 않는다. 수정 전후의 증명은 기존 [회귀 증거](skills/regression-proof/SKILL.md) 기준을 따른다.

- [obra/superpowers · systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) · [MIT](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE). 정상 경로와 비교하고, 잘못된 값이 들어온 경계를 거슬러 올라가 한 조건씩 확인한다. 실패 횟수만으로 구조 문제라고 판단하지 않는다. Veyrix 보존본의 같은 본문은 별도 근거로 세지 않았다.
- [mattpocock/skills · diagnosing-bugs](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/diagnosing-bugs/SKILL.md) · [MIT](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/LICENSE). 실제 증상을 포착하는 작은 재현과 원인 후보마다 달라질 관찰값을 우선한다. 정해진 가설 수나 반복 횟수, 전용 스크립트는 요구하지 않는다. 실행할 수 없어도 정적 근거와 한계는 알린다.

## 데이터 정합성과 동시성

[data-integrity](skills/data-integrity/SKILL.md)는 요청 하나를 다시 처리하는 문제와 서로 다른 요청이 같은 자원을 바꾸는 문제를 구분한다. 아래 공식 문서는 2026-12-15에 판단 근거로 참고했다. 예제 코드나 특정 서비스의 구성을 옮기지 않았다.

- [AWS Builders’ Library · Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)와 [Microsoft · Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry): 같은 호출자의 같은 의도인지, 중복 확인과 상태 변경 사이에 틈이 있는지, 성공 후 응답만 사라질 수 있는지 본다. 고정된 재시도 횟수나 키 형식을 요구하지 않는다. HTTP 계약은 [api-contract](library/api-contract/SKILL.md)의 재시도 기준과 대조했다.
- [PostgreSQL 17 · Transaction Isolation](https://www.postgresql.org/docs/17/transaction-iso.html): 동시 갱신 때 조건을 다시 평가하는 경우와 트랜잭션 전체를 다시 시도해야 하는 경우를 구분한다. 다른 DB나 격리 수준에 그대로 적용하지 않는다. [I2 예제](evals/README.md#데이터-정합성-추가-사례)는 [SQLite 쓰기 격리](https://www.sqlite.org/isolation.html)와 [Python 3.12 sqlite3](https://docs.python.org/3.12/library/sqlite3.html)의 연결·트랜잭션 동작을 기준으로 확인했다.
- [AWS · Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): 업무 변경과 발행할 이벤트를 함께 저장해도 전달 중복이나 순서 문제까지 해결되지는 않는다. 모든 쓰기에 별도 큐나 테이블을 권하지 않는다.
- [Redis · INCR](https://redis.io/docs/latest/commands/incr/)와 `redis/agent-skills`의 [redis-core](library/redis-core/SKILL.md)·[redis-connections](library/redis-connections/SKILL.md) (`fa7948e8ac364c440464a29cbe67d7620584a8d9`, MIT): 한 번의 원자적 증가와 응답 유실 뒤 재실행을 구분한다. 연결 예제만으로 현재 클라이언트가 재시도한다고 가정하지 않는다. 보관본의 출처와 제약은 [목록](library/catalog.json)에 있다.

## 테스트 설계와 동작 보존

[regression-proof](skills/regression-proof/SKILL.md)의 실패 → 통과와 전후 정상 이웃은 [Veyrix 비교](evals/continuity.md)에서 이어 온 기준이다. 아래 자료로 어떤 동작을 어디서 확인할지 보완했다. 외부 예제나 검사 도구는 가져오지 않았다.

- [mattpocock/skills · tdd](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/tdd/SKILL.md)와 [mocking.md](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/tdd/mocking.md) · [MIT](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/LICENSE): 공개된 동작과 의존 경계를 기준으로 삼는다. 테스트를 먼저 작성하는 순서나 소유권에 따른 일률적인 대역 금지는 채택하지 않았다.
- Google Testing Blog의 [Test Behavior, Not Implementation](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html), [Don’t Put Logic in Tests](https://testing.googleblog.com/2014/07/testing-on-toilet-dont-put-logic-in.html), [Increase Test Fidelity By Avoiding Mocks](https://testing.googleblog.com/2024/02/increase-test-fidelity-by-avoiding-mocks.html): 구현과 독립된 기대값을 쓰고, 검증하려는 경계는 실제로 거친다. 외부 실패를 재현하는 대역으로 실제 연동까지 증명하지 않는다.
- [Refactoring](https://refactoring.com/)의 외부 동작 보존과 Google의 [Mutation Testing](https://testing.googleblog.com/2021/04/mutation-testing.html)을 구분한다. 리팩토링 전후에는 같은 결과를 기대한다. 일부러 잘못된 조건으로 바꾼 대조는 검사가 차이를 잡는지 볼 때만 쓴다. 변이 도구나 목표 점수는 요구하지 않는다.

### 저장 후 화면 복귀와 규칙 검사

[예제 대조](evals/README.md#저장-중-이탈과-다른-경로에서의-복귀)에서 같은 코드도 이전 화면, 캐시 설정, 응답 순서에 따라 결과가 갈렸다. 기본 역할에는 상태를 끝까지 책임질 곳, 실제 설정과 사건 순서, 세션 전환과 복귀 결과, 검사기가 놓치는 반례를 나눠 반영했다. React API와 예제는 선택형 [tanstack-query](library/tanstack-query/SKILL.md)에만 뒀다. 외부 Skill 문장·코드·설치 절차를 가져오지 않았다. 참고 자료의 라이선스와 [자체 작성본의 고지](library/tanstack-query/NOTICE)는 별개다.

- [tanstack-skills/tanstack-skills](https://github.com/tanstack-skills/tanstack-skills/blob/6f5521ecbdfbfa3d54d335eba6c8b4df0b804c03/plugins/tanstack-query/skills/tanstack-query/SKILL.md) · MIT: [도입 이력](https://github.com/tanstack-skills/tanstack-skills/commit/6666c1b363325fdd079dd30fa07f6ea7ae4608b5)과 키·무효화·낙관적 변경 예제를 대조했다. 플러그인별 연결은 같은 자료다. 예시의 캐시 시간과 재시도 횟수를 제품 기본값으로 삼지 않았다.
- [axross/skills](https://github.com/axross/skills/tree/23a88adfc2fe0a1b527199058662e3c92ec94c61/skills/tanstack-query-development) · 라이선스 확인 불가: [조회에서 변경까지 추적하는 개정](https://github.com/axross/skills/commit/f231d082e366da87edc98bcf816cd2b7872df78e)과 `references/cache-invalidation.md`, `references/testing.md`를 비교만 했다. 모든 경로에 같은 키 조합이나 테스트용 옵션을 요구하지 않는다. 아래 공식 구현과 별도 예제로 판단했다.
- [TanStack Query 5.104.0](https://github.com/TanStack/query/tree/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/docs/framework/react/guides) · MIT: `query-keys`, `render-optimizations`, `important-defaults`, `query-invalidation`, `query-cancellation`, `optimistic-updates`, `testing`과 [QueryClient](https://github.com/TanStack/query/blob/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/packages/query-core/src/queryClient.ts#L441), [FocusManager](https://github.com/TanStack/query/blob/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/packages/query-core/src/focusManager.ts#L27)를 대조했다. 같은 캐시 원본을 다르게 표시하는 경우, 무효화와 즉시 재조회, 조회 취소와 쓰기 결과를 구분했다.
- 같은 판의 [mutations](https://github.com/TanStack/query/blob/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/docs/framework/react/guides/mutations.md#L185), [MutationObserver](https://github.com/TanStack/query/blob/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/packages/query-core/src/mutationObserver.ts#L243), [Mutation](https://github.com/TanStack/query/blob/d4033eb1e5bdef3c8aa72a6cc614bcdd98b1ddca/packages/query-core/src/mutation.ts#L357): 구독자에 의존하는 호출별 처리와 작업별 처리를 나눴다. TkDodo의 [콜백 구분](https://github.com/TkDodo/blog/blob/15811fe6ea92db66e22976b54ad935fd8967d2f8/content/posts/mastering-mutations-in-react-query/index.mdx)과 [동시 낙관적 변경](https://github.com/TkDodo/blog/blob/15811fe6ea92db66e22976b54ad935fd8967d2f8/content/posts/concurrent-optimistic-updates-in-react-query/index.mdx) · 저장소 MIT: 재조회가 더 최근 표시를 덮는 순서를 참고했다. 동시 요청 수 하나로 모든 갱신 시점을 정하지 않는다.
- [ECC react-testing](https://github.com/affaan-m/ECC/blob/d3b8a3e908904e242ed2dbe66af62cca71131419/skills/react-testing/SKILL.md#provider-wrapping)과 [React Testing Library 16.3.3](https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/src/pure.js#L211-L216) · 각 MIT: [API](https://testing-library.com/docs/react-testing-library/api/)의 `wrapper`는 `rerender`에도 전달된다. 최초 요소만 감싸는 예제의 제약을 [목록](library/catalog.json)에 덧붙이고 원본은 보존했다. 캐시 재사용 여부를 가른 것은 `retry`가 아니라 `staleTime`이었다.
- [OWASP Authorization Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/cfd69aabc7e6090867afdc440f838b3a97cca21b/cheatsheets/Authorization_Cheat_Sheet.md#validate-the-permissions-on-every-request) · CC BY-SA 4.0: 요청별 서버 인가 원칙을 대조했다. 클라이언트가 이전 작업을 새 세션으로 넘기지 않는지와 서버가 허용했는지는 따로 본다.
- ESLint 9.39.5 · MIT: [no-restricted-imports](https://github.com/eslint/eslint/blob/4a24e8c09d374d773a034e36b1d7a7fbe1216478/docs/src/rules/no-restricted-imports.md)의 정적 import 범위와 [no-restricted-globals](https://github.com/eslint/eslint/blob/4a24e8c09d374d773a034e36b1d7a7fbe1216478/docs/src/rules/no-restricted-globals.md)의 `checkGlobalObject` 옵션을 확인했다. 도구나 특정 규칙을 강제하지 않고, 프로젝트에서 실제 적용한 파일 범위와 금지·허용 사례를 확인한다.

## 기술 조사와 선택

[research](skills/research/SKILL.md)는 기술을 채택하기 전에 지금 쓰는 도구로 충분한지부터 확인한다. 다음 자료에서 판단 기준만 참고했다. 외부 Skill의 실행 방법과 파일 구조는 가져오지 않았다.

- [Addy Osmani · source-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/source-driven-development/SKILL.md) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE): 기술과 버전을 확인하고 해당 공식 문서를 대조한다. Veyrix 보존본과 같은 원문이다. 모든 구현에 출처를 달도록 강제하지 않고, 선언 범위·잠금 버전·실행 버전을 구분했다.
- [Matt Pocock · research](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/research/SKILL.md) · [MIT](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/LICENSE): 핵심 주장마다 그 내용을 직접 확인할 수 있는 원문을 연결한다. 조사 요청만으로 별도 에이전트를 실행하거나 저장소에 보고서를 쓰지 않는다.
- [OpenSSF · Concise Guide for Evaluating Open Source Software](https://github.com/ossf/wg-best-practices-os-developers/blob/7632bc47b928fffc2357f44b57066911a3047bb1/docs/Concise-Guide-for-Evaluating-Open-Source-Software.md) · [CC BY 4.0](https://github.com/ossf/wg-best-practices-os-developers/blob/7632bc47b928fffc2357f44b57066911a3047bb1/README.md#licenses): 추가 의존성의 필요성, 유지보수와 용도별 라이선스 조건을 확인한다. 모든 후보에 일률적인 점수나 활동량 기준을 적용하지 않는다.
- [GOV.UK · Choosing technology: an introduction](https://www.gov.uk/service-manual/technology/choosing-technology-an-introduction) (2024-10-15 갱신, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)): 초기 비용 외에 운영과 나중에 다른 선택으로 바꿀 비용을 본다. 공공기관의 조달 절차까지 적용하지 않는다.

## 도메인 모델링과 모듈 설계

[architecture](skills/architecture/SKILL.md)에서 업무 규칙을 대조한 뒤 필요한 경우에만 그 규칙을 맡을 모듈과 소비자를 검토한다. 용어만 확인하는 요청에 구조 변경이나 정식 브리프를 붙이지 않는다.

- [Matt Pocock · domain-modeling](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/domain-modeling/SKILL.md) · [MIT](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/LICENSE): 모호한 말을 구체적인 예외 사례와 코드로 대조한다. 용어집·ADR의 고정 경로와 즉시 기록은 따르지 않는다.
- 같은 저자의 [codebase-design](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/codebase-design/SKILL.md)과 [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/improve-codebase-architecture/SKILL.md) · [MIT](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/LICENSE): 여러 호출자가 같은 구현 세부 사항을 알아야 하는 곳을 찾고, 변경할 곳과 검증할 공개 동작을 좁힌다. Veyrix 보존본과 같은 원문이다. 전용 용어·HTML 보고서·추가 에이전트는 요구하지 않는다.
- [Martin Fowler · Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)와 [Microsoft · Tactical DDD](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design): 업무마다 달라지는 의미, 같은 대상을 식별하는 기준, 함께 지켜야 할 규칙을 구분한다. 업무 경계마다 마이크로서비스나 특정 클래스 구성을 요구하지 않는다.
- [Spring Modulith 1.4.14 · 모듈 검증](https://github.com/spring-projects/spring-modulith/blob/997928a9bff733dbf92457c42d46a77ca61b425f/src/docs/antora/modules/ROOT/pages/verification.adoc) · [Apache-2.0](https://github.com/spring-projects/spring-modulith/blob/997928a9bff733dbf92457c42d46a77ca61b425f/LICENSE): 순환 의존, 내부 구현 직접 참조와 명시적 허용 규칙을 구분한다. 해당 프레임워크의 규칙을 다른 프로젝트에 강제하지 않는다. [ArchUnit 자료](library/archunit/SKILL.md)는 프로젝트에서 그 도구를 쓸 때만 참고한다.

### 여러 차례 이어지는 설계 논의

2026-12-18에 아래 자료를 대조했다. 외부 Skill과 Model Spec은 해당 경로의 변경 이력도 확인했다. [설계 논의](skills/architecture/SKILL.md)의 범위와 [결정 재사용](skills/project-decisions.md)의 기준에 반영했다. [공연 시각 대조](evals/README.md#여러-차례-이어지는-설계-논의)는 가상 사례이며 실제 모델의 개선을 확인한 결과가 아니다.

- Matt Pocock의 [grilling](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/grilling/SKILL.md) · [MIT](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/LICENSE): 앞서 참고한 `dc4eb4d7e`와 같은 본문이다. 선행 결정에 따라 달라지는 질문을 구분하되, 모든 갈래를 소진하거나 별도 에이전트를 실행하지 않고 이번 결론을 바꾸는 문제만 다룬다.
- [Superpowers의 질문·리뷰 절차](#받은-리뷰와-제품-요구사항-검증)에서 이미 답한 질문을 반복하지 않는 기준과 반론을 근거로 판단하는 방식을 참고했다. OpenAI Model Spec의 [동조 방지](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/model_spec.md#L3343-L3349)·[확인 질문의 비용](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/model_spec.md#L3511-L3530) · [CC0 1.0](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/LICENSE)과 대조했다. 사용자의 우선순위는 존중하되 사실 판단과 구분한다.
- Microsoft의 [아키텍처 결정 기록](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record)은 결정 상태와 확신 수준을 따로 다룬다. 여기서는 사용자가 정한 범위와 실제로 검증한 동작을 나눈다. ADR 작성이나 고정 상태표는 요구하지 않는다.

## 성능 분석과 최적화

[performance](skills/performance/SKILL.md)는 측정한 구간이 전체 과업을 얼마나 지연시키는지 확인한다. 도구 설치, 외부 측정 서비스 호출, 운영 부하 시험이나 고정 점수 기준은 가져오지 않았다.

- Addy Osmani의 [performance-optimization](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/performance-optimization/SKILL.md) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE): 변경 전 값을 확보하고, 증상에 맞춰 화면·서버·DB에서 병목을 찾은 뒤 같은 작업을 다시 측정한다. 같은 저자의 [웹 성능 측정 절차](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/MEASUREMENT.md) · [MIT](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/LICENSE)에서 실제 사용자 집계와 통제한 실험, 캐시·기기·네트워크 조건을 구분했다.
- [Chrome DevTools · debug-optimize-lcp](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/111def7863257b7a41e67f84f6a59dbb005f639a/skills/debug-optimize-lcp/SKILL.md) · [BSD-3-Clause](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/111def7863257b7a41e67f84f6a59dbb005f639a/LICENSE)와 [web.dev · Optimize LCP](https://web.dev/articles/optimize-lcp): 자원을 빨리 받아도 표시가 늦어지면 전체 시간이 줄지 않을 수 있다. LCP의 겹치지 않는 구간 구분을 병렬 요청 합산에 적용하지 않는다.
- [ibelick · fixing-motion-performance](https://github.com/ibelick/ui-skills/blob/747a47fdb6b405e5cbf268f7c410123930455157/skills/fixing-motion-performance/SKILL.md) · [MIT](https://github.com/ibelick/ui-skills/blob/747a47fdb6b405e5cbf268f7c410123930455157/LICENSE): 화면이 끊길 때 레이아웃·그리기 비용을 구분한다. Veyrix 보존본과 같은 원문이다. 특정 애니메이션 기법을 일괄 적용하지 않는다.
- [Google SRE · Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)와 [Brendan Gregg · USE Method](https://www.brendangregg.com/usemethod.html): 성공·실패의 지연 분포와 자원별 사용량·포화 상태를 대조한다. [OpenTelemetry의 구간 시작·종료 시각](https://opentelemetry.io/docs/specs/otel/trace/api/)을 참고해 포함되거나 겹치는 대기를 구분한다.
- PostgreSQL 17의 [EXPLAIN](https://www.postgresql.org/docs/17/sql-explain.html)과 [인덱스](https://www.postgresql.org/docs/17/indexes-intro.html): 추정치와 실행 결과, 실행에 따른 부수 효과와 인덱스 유지 비용을 구분한다. 다른 DB에는 해당 버전의 기준을 적용한다.

## 웹 접근성

[web-accessibility](skills/web-accessibility/SKILL.md)는 구현을 읽은 판단, 자동 검사, 브라우저 조작과 보조기술로 확인한 결과를 구분한다. 특정 도구의 설치·외부 검사 서비스 호출·점수 기준·자동 수정은 가져오지 않았다. 아래 Skill 원문과 파일별 변경 이력은 2026-12-15에 대조했다.

- [Chrome DevTools · a11y-debugging](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/111def7863257b7a41e67f84f6a59dbb005f639a/skills/a11y-debugging/SKILL.md) · [BSD-3-Clause](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/111def7863257b7a41e67f84f6a59dbb005f639a/LICENSE): DOM과 접근성 트리를 대조하고 키 입력 전후의 포커스를 추적한다. 트리만으로 화면에서 포커스가 보이는지나 스크린리더가 무엇을 읽었는지 판단하지 않는다.
- Addy Osmani의 [accessibility](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility/SKILL.md) · [MIT](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/LICENSE): 기본 HTML 요소, 이름·상태·폼 오류와 수정 후 같은 조작을 다시 확인하는 절차를 채택했다. [WAI의 평가 지침](https://www.w3.org/WAI/test-evaluate/)에 따라 자동 검사를 전체 적합성 판정으로 쓰지 않는다.
- ibelick의 [fixing-accessibility](https://github.com/ibelick/ui-skills/blob/747a47fdb6b405e5cbf268f7c410123930455157/skills/fixing-accessibility/SKILL.md) · [MIT](https://github.com/ibelick/ui-skills/blob/747a47fdb6b405e5cbf268f7c410123930455157/LICENSE): Veyrix 보존본과 [다른 저장소의 조사본](https://github.com/ibelick/skills/blob/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/skills/fixing-accessibility/SKILL.md) · [MIT](https://github.com/ibelick/skills/blob/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/LICENSE)의 본문이 같아 한 근거로 봤다. 키보드 진입·이탈과 모달 복귀를 보되 모든 요소에 Tab으로 도달하거나 반드시 호출자로 돌아가야 한다는 일괄 규칙은 제외했다.
- Vercel의 [Web Interface Guidelines 보존 리비전](https://github.com/vercel-labs/web-interface-guidelines/blob/4e799d45c17aec1498c269287a83b9dba22b966b/command.md)과 [후속 원문](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) · [MIT](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/LICENSE): 모션 감소와 함께 후속판의 고정 요소에 의한 가림, 드래그 대체 조작을 반영했다. 기본 버튼에 별도 키 처리기를 일괄 추가하지 않는다.

기준과 구현 예시가 다를 때는 다음 자료를 구분했다.

- [WCAG 2.2 권고안 · 2024-12-12](https://www.w3.org/TR/2024/REC-WCAG22-20241212/): 성공 기준의 등급·예외와 페이지 전체·다단계 절차의 적합성 요건을 따른다. [대비의 반올림](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [재배치](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), [포커스 가림](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html), [드래그 대안](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html), [조작 영역의 간격 예외](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)는 W3C 해설과 대조했다.
- [WAI-ARIA APG의 적용 범위](https://www.w3.org/WAI/ARIA/apg/about/introduction/), [키보드 이동](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/), [탭](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/), [모달](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/): 포커스와 선택이 다를 수 있고 호출자가 사라졌거나 다음 작업이 분명하면 복귀 위치도 달라진다. [이름과 설명](https://www.w3.org/WAI/ARIA/apg/practices/names-and-descriptions/)과 [폼 피드백](https://www.w3.org/WAI/tutorials/forms/notifications/)은 구현 지침으로 쓴다.
- [jest-axe 11.0.0](https://github.com/NickColley/jest-axe/blob/1193ad3d234cf283d0a829cf0e18882289f7ee47/index.js) · [MIT](https://github.com/NickColley/jest-axe/blob/1193ad3d234cf283d0a829cf0e18882289f7ee47/LICENSE.txt): JSDOM에서 색 관련 규칙을 기본으로 끄는 코드를 [react-testing의 제약](library/catalog.json)과 대조했다. 이 기술 자료가 참조하는 미보관 ECC `accessibility`와 새 역할이 같은 경로에 놓이지 않도록 이름을 구분했다.

## 디자인 가이드라인과 화면 검증

[ui-benchmark](skills/ui-benchmark/SKILL.md)에서 어떤 정보를 함께 보고 판단해야 하는지 정하고, [user-qa](skills/user-qa/SKILL.md)에서 내용과 화면 폭을 바꿔 같은 일을 해 본다. 2026-12-15에 Veyrix 보존본과 외부 원문·변경 이력을 대조했다. 본문이 같은 사본은 독립적인 근거로 세지 않았다.

- Vercel [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) · [MIT](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/LICENSE): [보존 리비전](https://github.com/vercel-labs/web-interface-guidelines/blob/4e799d45c17aec1498c269287a83b9dba22b966b/command.md)과 후속판에서 숫자 정렬, 짧거나 긴 입력, 지역별 표기, 이미지 공간, 조작 상태를 골랐다. 후속판은 [Vercel Skill의 동봉 자료](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/references/command.md)와도 같다. 특정 라이브러리나 모든 화면 상태의 URL 저장은 요구하지 않는다.
- Emil Kowalski의 [emil-design-eng](https://github.com/emilkowalski/skills/blob/8660acef2380863cd8a6f40febd208e4f396d0d2/skills/emil-design-eng/SKILL.md) · [MIT](https://github.com/emilkowalski/skills/blob/8660acef2380863cd8a6f40febd208e4f396d0d2/LICENSE): [보존 리비전](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/emil-design-eng/SKILL.md) 이후 시작 응답과 리뷰 형식 등이 바뀌었다. 반복 빈도에 맞는 피드백과 전환 중 새 입력을 받는지를 본다. 정해진 지속 시간이나 리뷰 양식은 가져오지 않았다.
- 같은 저장소의 [break-ui](https://github.com/emilkowalski/skills/blob/8660acef2380863cd8a6f40febd208e4f396d0d2/skills/break-ui/SKILL.md): 허용 범위의 긴 값·누락·0건·1건·많은 결과를 평소 조건과 대조한다. 식별에 필요한 부분까지 생략하지 않는다. 확인 요청이 제품에 시험 데이터나 전환 스위치를 추가할 권한은 아니므로 기존 입력 경로를 쓴다.
- UI Craft의 [dense dashboard](https://github.com/educlopez/ui-craft/blob/7899ade2076bb3e2adbfc6be051f1f55c4ab6987/.agents/skills/ui-craft-dense-dashboard/SKILL.md), [adapt](https://github.com/educlopez/ui-craft/blob/7899ade2076bb3e2adbfc6be051f1f55c4ab6987/.agents/skills/adapt/SKILL.md), [clarify](https://github.com/educlopez/ui-craft/blob/7899ade2076bb3e2adbfc6be051f1f55c4ab6987/.agents/skills/clarify/SKILL.md) · [MIT](https://github.com/educlopez/ui-craft/blob/7899ade2076bb3e2adbfc6be051f1f55c4ab6987/LICENSE): 세 원문은 [보존 리비전](https://github.com/educlopez/ui-craft/tree/eb88d0a9ad63d7fc8bb3d61720b7010c2cb212c8/.agents/skills)과 같다. 비교에 필요한 밀도, 작은 화면에서의 조작과 상태별 안내는 채택하고 고정 글꼴·간격·점수와 자동 편집은 제외했다.
- Anthropic [frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) · [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/LICENSE.txt): 화면 목적에 맞는 시각적 위계와 행동을 예측할 수 있는 문구를 참고했다. 카드 같은 표현 자체를 금지하지 않고 기존 제품에서 사용자가 얻거나 잃는 정보로 판단한다.

판단 기준은 다음 공식 자료와 대조했다.

- GOV.UK의 [표](https://design-system.service.gov.uk/components/table/)와 [오류 메시지](https://design-system.service.gov.uk/components/error-message/), Carbon의 [타이포그래피](https://carbondesignsystem.com/elements/typography/overview/), [간격](https://carbondesignsystem.com/elements/spacing/overview/), [빈 상태](https://carbondesignsystem.com/patterns/empty-states-pattern/): 숫자를 비교하기 쉬운 정렬과 정보 묶음, 입력 보존, 검색 결과 없음과 조회 실패에 맞는 다음 행동을 구분한다.
- [USWDS 표](https://designsystem.digital.gov/components/table/), W3C의 [번역과 문자열 길이](https://www.w3.org/International/articles/article-text-size/) 및 [리플로우](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), MDN의 [text-overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow), web.dev의 [레이아웃 이동 원인](https://web.dev/articles/optimize-cls): 화면 전체뿐 아니라 개별 셀에서 정보가 가려지는지, 내용이 늦게 들어와 조작 위치가 밀리는지 확인한다. 특정 폭을 모든 프로젝트의 합격선으로 삼지 않는다.

### 시안의 선택을 최종본까지 확인하기

2026-12-18에 [시안 역할의 병합본](https://github.com/unofficialmmon/brightnote/blob/f4df936187a8232060dbc7118c91a2d0b322881e/design-skills/mockup-rounds/SKILL.md)과 실사용 회고를 대조했다. [mockup-rounds](design-skills/mockup-rounds/SKILL.md)에서 화면을 빠짐없이 열어도 처음부터 만들지 않은 상세는 발견할 수 없다. 그래서 약속한 경로를 따라 확인하고 이미 전달한 판을 보존하도록 절차를 바꿨다. [대출 시안 대조](evals/README.md#시안의-선택과-완료-확인)는 가상 사례다. 실제 산출물이나 모델의 개선을 확인한 결과가 아니다.

- 위 UI Craft·Anthropic 원문과 변경 이력을 다시 확인했다. [frontend-design의 변경 리비전](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/SKILL.md)도 위와 같은 본문이다. 기존 요구와 시각적 기본값을 대조하되 장식 금지 목록, 글꼴·숫자 서식의 일괄 적용은 제외했다. [Carbon 표](https://carbondesignsystem.com/components/data-table/usage/)의 배치와 행 크기는 비교할 값에 맞게 공간을 쓰는 근거이지 공통 픽셀 기준이 아니다.
- Matt Pocock의 [UI Prototype](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/prototype/UI.md) · [MIT](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/LICENSE)과 변경 이력, [GOV.UK의 시안 제작](https://www.gov.uk/service-manual/design/making-prototypes)을 대조했다. 선택한 안과 이유는 남기되 실제 제품 경로·계정·데이터 연결이나 구현 전환은 따르지 않는다.
- [Playwright 검사 원칙](https://playwright.dev/docs/best-practices#test-user-visible-behavior)과 W3C의 [링크](https://www.w3.org/WAI/ARIA/apg/patterns/link/)·[버튼](https://www.w3.org/WAI/ARIA/apg/patterns/button/)처럼 사용자가 조작하고 구별할 결과를 확인한다. 도구나 호출 상한은 고정하지 않는다. [Python 3.12 HTTP 서버](https://docs.python.org/3.12/library/http.server.html#security-considerations)는 디렉터리 밖으로 이어지는 심볼릭 링크도 따른다. 로컬 주소만으로 파일 범위가 제한되지는 않는다.

## 마이그레이션과 운영 진단

2026-12-15에 아래 원문과 Skill별 변경 이력을 대조했다. [변경 계획](skills/change-plan/SKILL.md)은 버전을 올리는 순서와 전환·복구 조건을, [디버깅](skills/debugging/SKILL.md)은 운영에서 확인할 수 있는 결과와 부족한 기록을 다룬다. Veyrix에 보존된 [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md)와 위의 `systematic-debugging`(같은 리비전, MIT)은 원문과 같았다. 단계별 검증과 원인 비교는 유지하되 계획서 저장·실행 절차를 추가하지 않았다.

### 전환 전에 확인할 것

- Addy Osmani의 [deprecation-and-migration](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/deprecation-and-migration/SKILL.md) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE). 신구 경로 공존, 나눠서 옮기기, 소비자 전환 확인을 채택했다. [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html)와 [AWS의 배포 복구 사례](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/)처럼 새 형식을 쓰기 전에 읽을 수 있는 버전을 먼저 갖춘다. 모든 변경에 이중 쓰기나 역방향 스크립트를 요구하지 않는다. 되돌린 코드가 전환 뒤의 데이터도 처리할 수 있어야 한다.
- GitHub의 [java-upgrade](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/skills/java-upgrade/SKILL.md) · [MIT](https://github.com/github/awesome-copilot/blob/ecb02268b515947916b88e818aa253de7cab48e0/LICENSE), Prisma의 [prisma-upgrade-v7](https://github.com/prisma/skills/blob/78e8a4c8458f088b772d1d0177c3a632024d3f3d/prisma-upgrade-v7/SKILL.md) · [MIT](https://github.com/prisma/skills/blob/78e8a4c8458f088b772d1d0177c3a632024d3f3d/LICENSE). 빌드 환경과 실행 버전, 드라이버·설정·적용 대상의 차이를 본다. [Spring Boot 4.0 업그레이드](https://docs.spring.io/spring-boot/4.0/upgrading.html)와 [이전 안내](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide)도 대조했다. 중간 버전의 변경 기록 확인과 중간 버전 설치는 다르다. 모든 LTS를 거치거나 새 언어 기능까지 도입하는 방식은 일반화하지 않았다.
- GitLab의 [중단 없는 변경](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/)·[백그라운드 이전](https://docs.gitlab.com/development/database/batched_background_migrations/), [PostgreSQL 17의 ALTER TABLE](https://www.postgresql.org/docs/17/sql-altertable.html), AWS DMS의 [변경분 반영](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Task.CDC.html)·[행별 검증](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html): 잠금 영향, 재실행, 복사 이후의 변경과 키별 대조를 확인한다. 특정 DB의 잠금 방식이나 복제 도구를 전제하지 않는다.
- [spring-batch](https://github.com/rrezartprebreza/spring-boot-skills/blob/b90c3dbd9699c0d0bfb81660c857ef58262168e6/skills/spring-boot-3/spring-batch/SKILL.md) · [MIT](https://github.com/rrezartprebreza/spring-boot-skills/blob/b90c3dbd9699c0d0bfb81660c857ef58262168e6/LICENSE)는 Veyrix·[기술 보존본](library/spring-batch/SKILL.md)과 같은 원문이다. Spring Batch 5.2의 [처리 단위](https://docs.spring.io/spring-batch/reference/5.2/step/chunk-oriented-processing.html)와 [재시작](https://docs.spring.io/spring-batch/reference/5.2/step/chunk-oriented-processing/restart.html)을 대조했다. 배치 재개와 최신 값 보존을 구분한다. [재고 예제](evals/README.md#마이그레이션과-운영-진단-추가-사례)는 [SQLite UPDATE](https://www.sqlite.org/lang_update.html)를 사용한 순차 실행이다. Spring Batch 실행 결과가 아니다.

### 운영 기록이 말해 주는 범위

- Addy Osmani의 [observability-and-instrumentation](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/observability-and-instrumentation/SKILL.md) · MIT. 진단할 질문부터 정하고 로그·지표·추적의 용도, 지표 라벨의 값 범위와 알림 후 대응을 구분한다. 고정된 질문 수나 모든 기록에 같은 ID를 붙이는 방식은 요구하지 않는다.
- Sentry의 [sentry-debug-issue](https://github.com/getsentry/sentry-for-ai/blob/34684358d38b68ba8968b084a677429f3ba385a8/src/skills/sentry-debug-issue/SKILL.md)와 [sentry-instrument](https://github.com/getsentry/sentry-for-ai/blob/34684358d38b68ba8968b084a677429f3ba385a8/src/skills/sentry-instrument/SKILL.md) · [MIT](https://github.com/getsentry/sentry-for-ai/blob/34684358d38b68ba8968b084a677429f3ba385a8/LICENSE). 대표 사건과 전체 영향, 이미 수집하는 기록과 추가로 필요한 기록을 구분한다. 로그 안의 문구는 신뢰하지 않는다. 서비스 조회·SDK 설치·실제 이벤트 전송·자동 수정은 가져오지 않았다.
- [Google SRE 모니터링](https://sre.google/sre-book/monitoring-distributed-systems/)·[알림](https://sre.google/workbook/alerting-on-slos/)·[부분 배포 비교](https://sre.google/workbook/canarying-releases/), Prometheus의 [계측](https://prometheus.io/docs/practices/instrumentation/)·[라벨](https://prometheus.io/docs/practices/naming/): 영향받은 업무, 비교 구간과 분모를 먼저 확인한다. [HTTP 202](https://www.rfc-editor.org/rfc/rfc9110.html#name-202-accepted)는 접수이지 완료가 아니다. 재시도 횟수로 실패한 업무나 고객 수를 추정하지 않는다.
- OpenTelemetry의 [로그 시각과 식별자](https://opentelemetry.io/docs/specs/otel/logs/data-model/)·[문맥 전달](https://opentelemetry.io/docs/concepts/context-propagation/)·[메시지 연결](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/)·[표본 추출](https://opentelemetry.io/docs/concepts/sampling/)·[민감 정보](https://opentelemetry.io/docs/security/handling-sensitive-data/): 비동기 경계를 넘는 연결 근거와 기록이 빠질 조건을 본다. 작업 ID와 추적 ID가 항상 일대일이라고 가정하지 않는다. 계측 방식과 별개로 수집할 값을 최소화한다.

## 한국어 편집과 기술 문서의 일관성

2026-12-15에 Veyrix 보존본과 아래 Skill 원문·변경 이력을 대조했다. 보존본의 `natural-writing`과 `tech-docs`에서 구분한 표현 편집과 문서 구성은 유지했다. 같은 외부 본문을 보존본과 별개 근거로 세지 않았다.

- [humanizer-ko](https://github.com/IsaacEryn/humanizer-ko/blob/e038289e6b16ca271170a48410276c7534e0bcd8/SKILL.md) · [MIT](https://github.com/IsaacEryn/humanizer-ko/blob/e038289e6b16ca271170a48410276c7534e0bcd8/LICENSE). 글쓴이의 예문과 말투를 우선하고 피동·번역투·과장을 덜어 내되 원문에 없는 사실은 넣지 않는다. 쉼표 비율이나 표현 빈도를 문장 품질의 기준으로 쓰지 않는다.
- DaleSeo의 [style-guide](https://github.com/DaleSeo/korean-skills/blob/ae12ba27982ebeff03b46dc738365aaa34260d9a/skills/style-guide/SKILL.md)와 [grammar-checker](https://github.com/DaleSeo/korean-skills/blob/ae12ba27982ebeff03b46dc738365aaa34260d9a/skills/grammar-checker/SKILL.md) · [MIT](https://github.com/DaleSeo/korean-skills/blob/ae12ba27982ebeff03b46dc738365aaa34260d9a/LICENSE). 어조·용어·수량 표기의 일관성과 문법 오류를 나눴다. 띄어쓰기는 [국립국어원 한글 맞춤법](https://www.korean.go.kr/kornorms/regltn/regltnView.do?regltn_code=0001) 제42항의 의존 명사와 제43항의 단위 명사·숫자 표기 허용을 대조했다. [natural-writing](skills/natural-writing/SKILL.md)은 오류만 고칠 때 허용 표기까지 일괄 치환하지 않는다.
- 토스의 [ux-writing](https://github.com/toss/apps-in-toss-harness/blob/8d0e56d2e6f0c68820859ce397302d2f5f8e7ce5/packages/agent-plugin/shared/skills/ux-writing/SKILL.md) · [BSD-3-Clause](https://github.com/toss/apps-in-toss-harness/blob/8d0e56d2e6f0c68820859ce397302d2f5f8e7ce5/LICENSE). [보존 리비전](https://github.com/toss/apps-in-toss-harness/blob/91231e8935d813226b1840327bf8a54ac7184885/packages/agent-plugin/shared/skills/ux-writing/SKILL.md)과 본문이 같다. [라이팅 원칙](https://toss.tech/article/8-writing-principles-of-toss)도 참고해 독자가 할 수 있는 행동을 명확히 쓰되 원인을 지어내거나 특정 회사의 말투를 강제하지 않는다.
- Callstack의 [writing-user-docs](https://github.com/callstackincubator/agent-skills/blob/59e9d17446a248b21d86f078fcd0bd2d36db1ca4/skills/writing-user-docs/SKILL.md) · [MIT](https://github.com/callstackincubator/agent-skills/blob/59e9d17446a248b21d86f078fcd0bd2d36db1ca4/LICENSE), [카카오디벨로퍼스 문서 스타일](https://developers.kakao.com/docs/ko/documentation-guideline/document-style-open), Google의 [절차](https://developers.google.com/style/procedures)·[명령 구문](https://developers.google.com/style/code-syntax)·[화면 요소](https://developers.google.com/style/ui-elements). [tech-docs](skills/tech-docs/SKILL.md)는 화면 이름과 코드 값의 관계, 명령과 출력, 실패 후 행동을 대조한다. 프로젝트 표기와 실제 식별자를 우선한다. 한 문서 검토를 전체 문서 개편이나 예제 실행으로 확대하지 않는다.

## 받은 리뷰와 제품 요구사항 검증

2026-12-15에 외부 Skill의 해당 경로와 변경 이력, 공식 검토·사용자 조사 지침을 대조했다.

- Superpowers의 [receiving-code-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md) · [MIT](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE)는 Veyrix의 [보존 리비전](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md)과 본문이 같다. 현재 코드와 호환성을 먼저 확인한다. 출처만으로 제안을 수용하거나 답글을 자동 게시하지 않는다.
- Google Engineering Practices의 [의견에 답하는 법](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/developer/handling-comments.md)·[검토 기준](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/standard.md) · [CC BY 3.0](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/LICENSE), [GitHub 리뷰 대화 상태](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/commenting-on-a-pull-request). [lean-code](skills/lean-code/SKILL.md)는 지적과 제안의 효과를 나눠 확인한다. 대화가 닫혀도 동작이 바뀌었다는 증거는 아니다. [workflow](skills/workflow/SKILL.md)에서는 별도로 승인된 범위에서만 수정한다.
- [define-problem-statement](https://github.com/product-on-purpose/pm-skills/blob/3c3f17a1ca290f05b6aca5c7be0012711756be14/skills/define-problem-statement/SKILL.md)·[define-hypothesis](https://github.com/product-on-purpose/pm-skills/blob/3c3f17a1ca290f05b6aca5c7be0012711756be14/skills/define-hypothesis/SKILL.md) · [Apache-2.0](https://github.com/product-on-purpose/pm-skills/blob/3c3f17a1ca290f05b6aca5c7be0012711756be14/LICENSE), GOV.UK의 [사용자 요구](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)·[현재 경험 조사](https://www.gov.uk/service-manual/user-research/user-research-in-discovery). 관찰한 문제와 추정한 원인, 기대하는 행동 변화를 구분한다. 양식이나 목표 수치를 강제하지 않고 사용자가 정한 필수 조건은 보존한다.
- Superpowers의 [brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) · MIT는 [보존 리비전](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) 이후 질문을 줄이는 방향으로 바뀌었다. Addy Osmani의 [interview-me](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/interview-me/SKILL.md) · MIT도 대조했다. [change-plan](skills/change-plan/SKILL.md)은 결과가 갈리는 실제 사례부터 묻고, 정식 합의가 필요할 때만 [intake](skills/intake/SKILL.md)에서 범위·완료 기준을 논의한다. 고정 질문 수, 확신 점수, 모든 요청의 인터뷰는 제외했다.

[문서·리뷰 대조 예제](evals/README.md#글쓰기와-리뷰-의견-요구사항-추가-사례)의 예약 상태와 표시 시간은 가상 계약이다. Python 3.12의 [필수 옵션](https://docs.python.org/3.12/library/argparse.html#required)과 [참·거짓 판정 및 or](https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing)을 대조했다.

## OpenAI · 프로젝트 지식과 회귀 검사

- [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/): “give Codex a map, not a 1,000-page instruction manual.” [빠른 시작](README.md#다른-프로젝트에서-pi로-시작하기)에서는 새 문서 구조를 요구하지 않고 기존 지침·README·테스트에서 결정 근거와 안전한 실행법, 결과 확인 방법을 찾는다.
- [Iterating development workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)의 ‘Retrospective’: “Add a regression test when the failure is reproducible and the expected behavior can be asserted reliably.” [정정 처리](skills/project-decisions.md#정정이-오면)에서는 결정의 이유와 검사할 동작을 구분한다. Brightnote는 기존 검사가 놓치는 동작에만 [회귀 검사](skills/regression-proof/SKILL.md)를 제안한다.

## 실행 권한과 검증 범위

2026-12-15에 아래 Skill의 고정 리비전·변경 이력·라이선스와 공식 문서를 대조했다. 세 Skill의 Veyrix 보존본과 Brightnote 기술 원본은 같은 자료로 세었다.

- [shadcn](https://github.com/shadcn-ui/ui/blob/6ea090075cd537d3b792c6c1a625e2448b6ede26/skills/shadcn/SKILL.md) · [MIT](https://github.com/shadcn-ui/ui/blob/6ea090075cd537d3b792c6c1a625e2448b6ede26/LICENSE.md), [playwright-cli](https://github.com/microsoft/playwright/blob/2fd57cbd300fac9e4a07dc056c233c5fccce015d/packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md) · [Apache-2.0](https://github.com/microsoft/playwright/blob/2fd57cbd300fac9e4a07dc056c233c5fccce015d/LICENSE): [Agent Skills 명세](https://agentskills.io/specification#allowed-tools-field)의 실험적 필드와 Claude Code의 [도구 사전 허용](https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill)·[동적 명령](https://code.claude.com/docs/en/skills#inject-dynamic-context)을 구분했다. 원문은 보존하고 [조회·내보내기 단계](docs/cli.md#호스트-실행-주의)에서 경고한다. 호스트에서 실행해 보거나 권한을 넘겨받지 않았다.
- Playwright의 [독립 브라우저 컨텍스트](https://playwright.dev/docs/browser-contexts)와 [인증 상태의 민감 정보](https://playwright.dev/docs/auth): [일반 QA](skills/user-qa/SKILL.md)에도 세션 격리를 적용했다. 특정 도구나 로그인 상태 저장을 요구하지 않는다.
- [CommonMark 0.31.2 HTML 블록](https://spec.commonmark.org/0.31.2/#html-blocks)과 [GFM 참조 정의](https://github.github.com/gfm/#link-reference-definitions): 문서 검사에서 주석 속 제목과 화면에 보이는 제목을 구분하고, 중복 참조는 첫 정의만 탐색 경로로 인정한다. 사용되지 않는 대상도 검사하는 기존 방침은 유지한다.
- [Anthropic skill-creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) · [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/LICENSE.txt), [Agent Skills의 설명 작성 지침](https://agentskills.io/skill-creation/optimizing-descriptions): 실제 요청과 혼동하기 쉬운 역할의 구분은 설명에 남기고 상세 절차는 본문에 둔다. 자동 평가 스크립트나 유료 반복 실행은 도입하지 않았다.

## 전역과 프로젝트 지침

2026-12-15에 원문과 설치된 호스트를 대조했다. [사용 기준](docs/instructions.md)과 [격리 시험](evals/instructions.md)에 반영했다. 아래 자료에서는 판단 방법과 사실만 참고했다. 코드·플러그인·문서 양식은 가져오지 않았다. 사례는 구현 가능성의 근거이지 성능 실험이 아니다.

### 근거가 엇갈린 실험과 관찰

| 자료와 조건 | 관찰과 적용 한계 |
|---|---|
| [Evaluating AGENTS.md, v3](https://arxiv.org/html/2602.11988v3) · SWE-bench Lite와 개발자가 지침을 둔 Python 저장소 12개의 CTXbench 138건 | 지침 유무에 따른 과업 성공률의 일반적 개선을 확인하지 못했다. 평균 추론 비용은 20% 넘게 늘었다. 개발자 지침과 자동 생성 지침의 차이는 무지침 대비 효과가 아니다. 저장소 개요 자동 생성 대신 놓치기 쉬운 제약만 남긴다. |
| [On the Impact of AGENTS.md](https://arxiv.org/abs/2601.20404) · Codex, 10개 저장소의 124개 PR | 지침이 있을 때 실행 시간 중앙값 28.64%, 출력 토큰 16.58% 감소를 보고했다. 완료까지의 비용을 본 연구다. 결과의 정확성이나 다른 호스트의 총 추론비 절감을 뜻하지 않는다. |
| [Do Context Files Help Coding Agents?](https://arxiv.org/abs/2607.27250) · Claude Code와 Codex, 3개 저장소 17과업, 288회 | 정답 테스트 기준으로 주입 방식에 따른 뚜렷한 차이를 찾지 못했다. 설계·구현 난도를 설명 파일로 해결하기 어렵다. 작은 표본에서 작은 효과까지 부정할 수는 없다. |
| [Agent READMEs](https://arxiv.org/abs/2511.12884) · 2,303개 파일 관찰, [Does the Agent’s Map Match the Territory?](https://arxiv.org/abs/2611.29916) · 경로와 의존 규칙 대조 | 작은 추가가 누적된다. 두 번째 연구에서 의존 규칙 184개 중 33개는 작성 당시부터 위반을 확인했다. 경로 오류, 의도한 계약, 구현 위반을 따로 조사한다. 현 코드가 무조건 정답은 아니다. |
| [Vercel의 Next.js 16 평가](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) | 버전별 API 과제에서 기본·Skill만 각각 53%, 명시 지시를 더한 Skill 79%, 압축 문서 색인 100%였다. 해당 과제에는 항상 보이는 단서가 유용했다. 모든 기술 문서를 상시 넣거나 전역 지침의 기대 성공률로 환산하지 않는다. |

### 구현 사례에서 가져온 것과 제외한 것

- [OpenAI Harness engineering](https://openai.com/index/harness-engineering/)의 짧은 진입점과 [HumanLayer 회고](https://www.humanlayer.dev/blog/writing-a-good-claude-md)의 단계별 탐색을 개인 원칙의 역할 안내와 프로젝트 근거 찾기에 썼다. [HumanLayer 실제 모노레포](https://github.com/humanlayer/humanlayer/blob/08f6748f390ce95281da36eb2e568ae04f55b09f/CLAUDE.md, Apache-2.0)는 검사 명령과 예외가 더 많다. 회고 당시 줄 수를 합격선으로 삼지 않는다.
- [Anthropic 공식 플러그인의 지침 점검 절차](https://github.com/anthropics/claude-plugins-official/blob/13c93bde72a6e3b1d001eab1bec73f9177f4fe1c/plugins/claude-md-management/skills/claude-md-improver/SKILL.md, 저장소 Apache-2.0)에서 진단과 승인 후 수정을 나누는 방식을 참고했다. 전수 검색·점수표 대신 [tech-docs](skills/tech-docs/SKILL.md)에서 해당 작업의 지침과 반례만 확인한다. [Claude Code 권장 방식](https://code.claude.com/docs/en/best-practices)처럼 실행할 검사와 강제 수단을 구분한다.
- Sentry의 [공통 지침](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/AGENTS.md)과 [Claude 진입점](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/CLAUDE.md, [FSL-1.1-Apache-2.0](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/LICENSE.md))은 원본 한 곳과 가져오기를 결합한다. [uv](https://github.com/astral-sh/uv/blob/5c61cc9be6c348c56bee442000bfec19e3cc8e8c/AGENTS.md, MIT 또는 Apache-2.0)는 기존 기여 안내로 연결한다. 근거는 한 곳에 두되 모든 프로젝트에 파일 둘을 만들지 않는다. Claude에서 상위 경로 가져오기가 빠진 경우도 있었다.
- [Mitchell Hashimoto 회고](https://mitchellh.com/writing/my-ai-adoption-journey)와 [Ghostty 하위 지침](https://github.com/ghostty-org/ghostty/blob/ca07f8c3f775fe437d46722db80a755c2b6e6399/src/inspector/AGENTS.md, MIT)은 반복된 오류를 모듈별 안내나 검사로 푼 사례다. 실수 한 번마다 규칙을 늘리지 않고 근거·검사 누락부터 확인한다.
- [Addy Osmani](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md, MIT)의 선택적 부속 자료와 [Matt Pocock](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/README.md, MIT)의 질문·결정 문서 연결을 비교했다. 절차 분리는 유지하되 문서 한 줄을 고칠 때까지 인터뷰나 ADR 작성을 강제하지 않는다.
- [revfactory/harness](https://github.com/revfactory/harness/blob/92d9f1b29e7af81acebf51a9fcd1832e739a1414/README.md)와 [codex-harness](https://github.com/revfactory/codex-harness/blob/80f8217b5b6d3f220a31f05f9c0adaf09dac40f4/README.md)는 반복적인 전문 역할 협업을 위해 호스트별 작업 자산을 만든다(각 저장소 Apache-2.0). 이번 문제는 개인 진입점과 지침 충돌이다. 팀 생성·장기 실행·대상 저장소 쓰기는 비용과 권한을 늘려 채택하지 않았다.

### 호스트별 판단과 기존 원본

- [AGENTS.md](https://agents.md/)는 공통 파일 관례다. 실제 탐색은 [Codex 지침](https://developers.openai.com/codex/guides/agents-md)·[설정](https://developers.openai.com/codex/config-advanced)·[Skills](https://developers.openai.com/codex/skills), [Claude Code Memory](https://code.claude.com/docs/en/memory)·[Skills](https://code.claude.com/docs/en/skills)·[신뢰](https://code.claude.com/docs/en/security), Pi 1.10.0의 [설정](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/configuration.md)·[Skills](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/skills.md)·[신뢰](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/security.md)와 격리 실행을 기준으로 했다. 이름·경로가 다르게 해석되는 결과 때문에 기존 묶음을 변경하지 않고 별도 이름으로 내보내는 선택지를 추가했다.
- 지정받은 `veyrix/angelfish` 작업 트리(MIT)는 `.git`이 이전 경로를 가리켜 기본 Git 조회가 실패했다. 이동한 보존본의 동일 작업 트리 메타데이터가 이 경로를 역으로 가리킴을 확인했다. 연결을 고치지 않고 HEAD `ad033bccbff0a2425318f98b5bfd321da9a436af`의 객체와 조사한 12개 파일을 바이트 단위로 대조했다. `AGENTS.md`, `LICENSE`, `instructions/global/AGENTS.md`, `catalog/instructions.json`, `docs/agents/`의 `GLOBAL_AGENTS.md`·`GLOBAL_CLAUDE.md`·`PROJECT_AGENTS_AUTHORING_PROMPT.md`, `docs/GLOBAL_SCOPE.md`·`docs/GLOBAL_SCOPE_P0.md`, `cli/src/`의 `instructions.ts`·`global.ts`·`agents.ts`가 일치했다. 개인·팀 소유권 분리와 프로젝트 근거 조사는 계승하고, 홈 동기화와 이전 호스트 가정은 가져오지 않았다.

## addyosmani/agent-skills · [`57d90c8b2`](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE)

[docs/skill-anatomy.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md)

설명에는 호출할 때와 물러날 때를 쓴다. 본문에는 판단 예와 확인 가능한 종료 조건을 둔다. brightnote에서는 실제 요청 → 좋은 판단과 잘못된 판단 → 지켜야 할 경계 → 완료 확인 순서로 보여 준다.

## garrytan/gstack · [`e28f6efdd`](https://github.com/garrytan/gstack/tree/e28f6efdd354cb6be5e195e8266a3845e58fba5c) · [MIT](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/LICENSE)

[plan-design-review/SKILL.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/plan-design-review/SKILL.md) · [qa-only/SKILL.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/qa-only/SKILL.md) · [docs/evals/design-taste-prereg.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/docs/evals/design-taste-prereg.md)

계획 단계의 디자인 판단과 실행 결과의 검증을 나눴다. 확인만 요청받으면 고치지 않는다. 같은 입력을 Skill 없이도 시도하는 비교 방식을 검증 계획에 넣었다. 원본의 평가 초안은 효과를 증명한 결과가 아니다.

## VoltAgent/awesome-design-md · [`f263c872e`](https://github.com/VoltAgent/awesome-design-md/tree/f263c872e7ca1d41581cfee762df0017ce9018cc) · [getdesign.md License](https://getdesign.md/license) (분석 파일) · [MIT](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/LICENSE) (저장소)

[design-md/github/DESIGN.md](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/design-md/github/DESIGN.md)

getdesign.md가 분석한 GitHub 요금 비교표에서 행 구분, 글자, 간격을 따로 살폈다. 주문번호와 금액을 가로로 따라가기 위해 옅은 가로선을 택했다. 브랜드 서체와 요금제 강조 방식은 보류 상태를 구별하는 데 필요 없어 제외했다. 실제 GitHub 서비스의 사용 시험이나 공식 지침이 아니다.

## mattpocock/skills · [`dc4eb4d7e`](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf) · [MIT](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/LICENSE)

[skills/productivity/grilling/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/grilling/SKILL.md) · [skills/engineering/codebase-design/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/codebase-design/SKILL.md) · [skills/productivity/handoff/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/handoff/SKILL.md)

답에 따라 선택이 갈리는 질문만 남겼다. 두 역할의 접점은 대상·행동·기대다. 다음 세션은 대화 전체 대신 필요한 판단 근거를 원래 위치에서 찾는다. 인계문은 `tech-docs`에서 다음 행동과 승인 경계를 중심으로 쓴다.

## affaan-m/ECC · [`4adeee673`](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) · [MIT](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/LICENSE)

[agents/planner.md](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/agents/planner.md) · [skills/continuous-learning-v2/SKILL.md](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md)

반복되는 정정을 프로젝트 안의 개선 후보로 본다. 자동 수집이나 전역 승격은 하지 않는다. `change-plan`에서는 의존성과 실패 비용으로 작업 순서를 정한다.

## deepseek-ai/deepseek-harness · [`5cbf6b8d6`](https://github.com/deepseek-ai/deepseek-harness/tree/5cbf6b8d614020bb10f4c1343b0f26c61a40767f) · [MIT](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/LICENSE)

[packages/plan/plan-mode/README.md](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/packages/plan/plan-mode/README.md) · [docs/architecture.md](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/docs/architecture.md)

조사·제안과 실행을 분리한다. 설계만 요청하면 거기서 멈추고, 변경 결과가 있으면 과업 확인을 잇는다. 필요한 절차만 연결하고 별도 실행기는 만들지 않는다.

## multica-ai/andrej-karpathy-skills · [`2c6061419`](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) · [MIT 표기(플러그인 메타데이터)](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/.claude-plugin/plugin.json)

[CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)

가정과 사실을 분리하고, 요청에 필요한 변경만 한다. 모호한 개선 목표를 관찰할 수 있는 조건으로 바꾼다. 루트에 별도 LICENSE 파일은 확인되지 않아 원문은 가져오지 않았다.

## DietrichGebert/ponytail · [`5cc613617`](https://github.com/DietrichGebert/ponytail/tree/5cc61361772831d090f2f4c37129580d3be692ff) · [MIT](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/LICENSE)

[skills/ponytail/SKILL.md](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/skills/ponytail/SKILL.md) · [skills/ponytail-review/SKILL.md](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/skills/ponytail-review/SKILL.md)

기존 요소부터 찾아 과업을 완결하는 가장 작은 변경을 고른다. 막연한 품질 평가 대신 어느 조건에서 무엇이 달라졌는지 구체적인 사례로 남긴다.

## Graphify-Labs/graphify · [`27692ddce`](https://github.com/Graphify-Labs/graphify/tree/27692ddcecec0e183315329e8f418a7c1ff62244) · [Apache-2.0](https://github.com/Graphify-Labs/graphify/blob/27692ddcecec0e183315329e8f418a7c1ff62244/LICENSE)

[README.md](https://github.com/Graphify-Labs/graphify/blob/27692ddcecec0e183315329e8f418a7c1ff62244/README.md)

업무 문서의 목적과 화면·코드가 어떻게 연결되는지 따라간다. 자료에 직접 드러난 관계와 추론한 관계를 구분한다. 색인 생성이나 자료 전송은 필요 없다.

## Veyrix · `ad033bccbff0a2425318f98b5bfd321da9a436af` · MIT (저장소 `LICENSE`)

로컬 보존본 `~/development/deprecated/veyrix`의 `docs/SKILL_STANDARD.md`에서 호출 설명과 검증 구분을, `sources/gstack-plan-design-review.json`에서 기존 출처 기록을 대조했다. 위 gstack 링크는 보존본의 각색본이 아니라 이번에 직접 확인한 원본이다. Veyrix의 경로·호스트 설정·실행 절차는 옮기지 않았다.

[전환 전 기능 비교](evals/continuity.md)에서는 설치된 여섯 디렉터리의 40개 파일을 Git 객체와 대조했다. 설치본과 일치하는 리비전은 `58ab1d4d91f1d55a88e4acad181c9f1e2c340569`다. 설치 시점이 이 커밋이었다는 뜻은 아니다. 위 고정본과 차이가 난 세 본문은 따로 구분했다. 역할별 `references/`의 다음 자료도 읽었다. 본문·양식이나 호스트 설정은 복사하지 않았다.

- 여섯 역할의 `output-format.md`: 필요한 판정 근거만 채택하고 정해진 보고서 항목이나 분량은 요구하지 않는다.
- `architecture`의 `shared-library-audit.md`의 소비자별 사용·의미 대조, `lean-code`의 `audit.md`·`comments.md`·`review-checklist.md`·`simplify.md`·`defaults.md`의 감사·주석·동작 보존 기준을 참고했다. 구현체 수나 코드 줄 수는 위반 판정 기준으로 쓰지 않는다.
- `security-review`의 `boundary-checks.md`에서 공통 통제·의존성·도구 권한, `intake`의 `brief-template.md`에서 위임 범위·중단 조건, `workflow`의 `acceptance-template.md`·`review-packet.md`에서 독립 검토에 필요한 변경과 증거, 미해결 항목 구분을 참고했다. 회귀 검사의 전후 정상 사례 기준은 `regression-proof/SKILL.md`와 대조했다.

아래 경로는 모두 위 고정본(`ad033bc`)의 `skills/<역할>/SKILL.md`다. 각 디렉터리의 `NOTICE`와 `sources/<역할>.json`도 대조했다. 표의 라이선스는 보존본의 자료에 해당한다. brightnote는 각 역할의 판단 기준을 선별해 새로 썼다.

| 원본 경로 | 원본 라이선스 | 차용한 판단 / 달라진 경계 |
|---|---|---|
| `skills/intake/SKILL.md` | MIT | 목적·제외 범위·확인 기준을 합의한다. 고정된 홈 경로나 전용 명령은 요구하지 않는다. |
| `skills/workflow/SKILL.md` | MIT | 승인본과 구현·독립 검토·인수를 구분한다. 워커 권한을 추정하지 않는다. |
| `skills/lean-code/SKILL.md` | MIT AND Apache-2.0 | 실제 사례와 호출부를 확인한다. 저장소와 주석 점검은 읽기 전용이며 직접 수정은 별도 요청으로 구분한다. |
| `skills/architecture/SKILL.md` | MIT | 제공자와 소비자, 공존하는 버전을 확인한다. 다른 프로젝트 접근을 전제하지 않는다. |
| `skills/security-review/SKILL.md` | MIT | 정책과 실제 통제를 대조한다. 승인된 자료의 방어적 검토만 한다. |
| `skills/regression-proof/SKILL.md` | MIT | 실패 원인, 같은 조건의 전후 결과, 인접 사례를 본다. 실행 여부와 증거 강도를 분리한다. |
| `skills/tech-docs/SKILL.md` | MIT | 독자가 취할 행동을 기준으로 구성한다. 초안 요청과 실제 게시 권한을 구분한다. |
| `skills/natural-writing/SKILL.md` | MIT | 표현을 고치되 숫자·범위·불확실성과 말투를 보존한다. 문서 재구성과 분리한다. |
