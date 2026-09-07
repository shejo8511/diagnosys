# Phase 8 frontend compatibility matrix

Verified on 2026-08-30 from official release documentation and npm `latest`
metadata. Every selected package is a stable release: no alpha, beta, RC,
canary, experimental channel, or React Compiler package is installed.

| Component | Selected | Compatibility evidence | Decision |
| --- | --- | --- | --- |
| Node.js | 24.20.0 `Krypton` LTS | Node's [v24 archive](https://nodejs.org/en/download/archive/v24) identifies 24.20.0 as the latest v24 LTS; official tarball checksum verified locally | supported LTS baseline |
| npm | 11.19.0 | bundled by the verified Node 24.20.0 distribution | sole package manager |
| React / React DOM | 19.2.8 / 19.2.8 | React documents [19.2 as current stable](https://react.dev/versions); npm patches match and React DOM requires React 19.2.8 | compatible pair |
| TypeScript | 6.0.3 | latest stable 6.x npm patch; `typescript-eslint` accepts TypeScript `<6.1.0`; official [6.0 release notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html) reviewed | Phase 8 mandated 6.x, strict mode |
| Vite | 8.2.2 | stable npm release; [Vite 8 requires](https://v8.vite.dev/blog/announcing-vite8) Node 20.19+ or 22.12+ | Node 24 satisfies engine |
| `@vitejs/plugin-react` | 6.1.1 | peer dependency `vite ^8.0.0`; Node 20.19+/22.12+ | compatible, Compiler peer not installed |
| React Router | 8.3.1 | official [v8 changelog](https://reactrouter.com/home/changelog) requires Node 22.22+, React/DOM 19.2.7+, and Vite 7+ | all minimums satisfied |
| TanStack Query | 5.102.8 | current [v5 documentation](https://tanstack.com/query/latest/docs/framework/react) and React 18/19 peer range | compatible server-state layer |
| Vitest | 4.1.11 | peer range includes Vite 8; [Vitest 4 migration guide](https://vitest.dev/guide/migration) requires Vite 6+ and Node 20+ | compatible test runner |
| jsdom | 30.0.1 | engine requires Node 22.22.2+, 24.15.0+, or 26+ | Node 24.20 satisfies engine |
| ESLint | 10.9.1 | official [ESLint 10 guidance](https://eslint.org/docs/latest/use/migrate-to-10.0.0) uses flat config; Node 24 accepted | one flat-config lint stack |
| `typescript-eslint` | 8.68.0 | peers accept ESLint 8/9/10 and TypeScript 4.8 through `<6.1` | compatible with ESLint 10 + TS 6.0 |

The system Node is 22.14.0 and is deliberately not used because it is below
React Router 8's 22.22.0 minimum. Phase 8 validation uses the official
Node 24.20.0 macOS x64 archive from a task-owned temporary directory; `.nvmrc`
provides the repeatable developer selection.

`REACT_COMPILER = NOT_ENABLED`

`FRONTEND_COMPATIBILITY_STATUS = PASS`
