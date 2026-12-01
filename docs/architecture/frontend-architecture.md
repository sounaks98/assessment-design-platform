# Frontend architecture

- **App Router** under `apps/web/src/app`.
- **Feature folders** under `src/features/*` for future domain UI (scaffold includes routes and shared shell).
- **Shared components** — layout, navigation, UI primitives, placeholder states.
- **Data fetching** — TanStack Query via `providers/query-provider.tsx`.
- **State** — Zustand stores (to be added per feature).
- **Forms** — React Hook Form + Zod.
- **Rich text / math** — TipTap and KaTeX (dependencies present; integration deferred).

The app is responsive and PWA-ready (`public/manifest.webmanifest`).