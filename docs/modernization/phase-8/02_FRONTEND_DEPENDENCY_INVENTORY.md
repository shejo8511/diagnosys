# Phase 8 frontend dependency inventory

All 21 direct packages are exact stable pins in `package.json` and
`package-lock.json`. `npm install` resolved 234 total packages. The definitive
`npm audit` found zero advisories at every severity.

| Package | Version | Type | Purpose | Required | Security status |
| --- | --- | --- | --- | --- | --- |
| `react` | 19.2.8 | runtime | component runtime | yes | 0 advisories |
| `react-dom` | 19.2.8 | runtime | browser renderer | yes | 0 advisories |
| `react-router` | 8.3.1 | runtime | isolated `/app/` routing | yes | 0 advisories |
| `@tanstack/react-query` | 5.102.8 | runtime | remote/server state | yes | 0 advisories |
| `typescript` | 6.0.3 | development | strict static types | yes | 0 advisories |
| `vite` | 8.2.2 | development | dev server, proxy, build | yes | 0 advisories |
| `@vitejs/plugin-react` | 6.1.1 | development | React transform/HMR | yes | 0 advisories |
| `vitest` | 4.1.11 | development | one test runner | yes | 0 advisories |
| `jsdom` | 30.0.1 | development | browser-like test environment | yes | 0 advisories |
| `@testing-library/dom` | 10.4.1 | development | DOM test primitives/peer | yes | 0 advisories |
| `@testing-library/react` | 16.3.3 | development | component rendering tests | yes | 0 advisories |
| `@testing-library/user-event` | 14.6.6 | development | keyboard/click interaction tests | yes | 0 advisories |
| `eslint` | 10.9.1 | development | sole lint engine | yes | 0 advisories |
| `@eslint/js` | 10.0.1 | development | official recommended JS rules | yes | 0 advisories |
| `typescript-eslint` | 8.68.0 | development | typed TypeScript linting | yes | 0 advisories |
| `eslint-plugin-react-hooks` | 7.1.1 | development | hook correctness | yes | 0 advisories |
| `eslint-plugin-react-refresh` | 0.5.5 | development | safe HMR exports | yes | 0 advisories |
| `globals` | 17.11.0 | development | explicit browser/Node lint globals | yes | 0 advisories |
| `@types/react` | 19.2.18 | development | React TypeScript declarations | yes | 0 advisories |
| `@types/react-dom` | 19.2.5 | development | React DOM declarations | yes | 0 advisories |
| `@types/node` | 24.13.3 | development | Node 24 config/test declarations | yes | 0 advisories |

Deliberately absent: Axios, Redux, Zustand, Tailwind, Bootstrap, jQuery, a UI
mega-framework, form/schema libraries, Jest, MSW, analytics, Sentry, React
Compiler, WebSocket clients, JWT libraries, and CORS middleware. Native
`fetch` stubs are sufficient for the current test volume.

`DIRECT_RUNTIME_DEPENDENCIES = 4`

`DIRECT_DEVELOPMENT_DEPENDENCIES = 17`

`FRONTEND_DEPENDENCY_POLICY_STATUS = PASS`
