# ADR-002 — Frontend technology

## STATUS

Proposed by audit; implementation not started.

## CONTEXT

The UI has 25 private templates. Most are forms/tables; one 507-line camera/capture template is interaction-heavy. There is no public SEO/SSR/SSG requirement and no Node toolchain.

## PROBLEM

Improve safety/testability and enable future APIs without paying for an unnecessary SPA rewrite.

## ALTERNATIVES

1. Modernized Django templates.
2. React + TypeScript + Vite.
3. Next.js.
4. Angular.
5. Django templates with TypeScript islands.

## DECISION

Use **modernized Django templates plus isolated TypeScript modules**, first for capture; introduce Vite only when extracting that module. Do not introduce React/Next/Angular now.

## RATIONALE

This preserves forms/session/CSRF and visual parity while adding type safety/testing where complexity exists. API-first cases remain reusable by mobile and a future SPA. Next's SEO/SSR benefits and Angular's application shell do not match current needs.

## CONSEQUENCES

- Server and UI remain same-origin and deploy together.
- Inline JS must migrate to testable modules progressively.
- React can be adopted later without changing API/domain contracts.

## RISKS

- Templates can become coupled again without component conventions.
- Two asset paths during transition.
- Browser camera behavior needs Playwright/device mocks.

## MIGRATION_IMPACT

No frontend big bang. Keep each legacy template until E2E parity; route/feature flags allow rollback.
