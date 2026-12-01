# Semantic Directory: where things live

A short map of the Semantic Directory template for Lab 5. Checked against `templates/semantic-directory` in [microsoft/awesome-rayfin](https://github.com/microsoft/awesome-rayfin) at commit `845b3fc` (24 November 2026). Point your agent at this file if it gets lost.

## Run it

| Command | What it does |
| --- | --- |
| `npm run dev` | Runs `rayfin env --framework vite` first (`predev`), then `vite`. Demo mode at `http://localhost:5173`. |
| `npm test` | Vitest suite. |
| `npx tsc -b` | Type check. |
| `npm run build` | Runs `npx fabric-app-data generate -o src/fabric.generated.ts`, then `tsc -b`, then `vite build`. |
| `npm run build:demo` | Regenerates the Contoso Sales demo bundle from `scripts/build-demo-data.mjs`. |
| `npm run lint` | ESLint. |

## Demo mode or Live mode

| File | Role |
| --- | --- |
| `src/main.tsx` | Calls `bootstrapAuth()`, then renders `Root`. |
| `src/services/rayfin-auth.service.ts` | `bootstrapAuth()` returns `null` (Demo mode, no sign-in) unless all five values are set: `VITE_RAYFIN_API_URL`, `VITE_RAYFIN_PUBLISHABLE_KEY`, `VITE_FABRIC_WORKSPACE_ID`, `VITE_FABRIC_ITEM_ID`, `VITE_FABRIC_PORTAL_URL`. |
| `src/root.tsx` | With an auth service, wraps the app in `AuthProvider` and `AuthGate`. Without one, renders the app directly. |
| `src/lib/model-config.ts` | `isModelConfigured()` is false while `src/fabric.generated.ts` holds the all-zero GUIDs. |
| `fabric.yaml` | The `model` semantic model binding. Placeholder GUIDs by default. |
| `src/fabric.generated.ts` | Generated from `fabric.yaml` by `fabric-app-data generate`. Do not edit by hand. |
| `rayfin/.env.example`, `.env.example` | What `rayfin up` and `rayfin env` would fill in. Not needed for Demo mode. |

## Data

| File | Role |
| --- | --- |
| `scripts/build-demo-data.mjs` | Hand-written Contoso Sales model: `TABLES`, `COLUMNS`, `MEASURES`, `RELATIONSHIPS`, plus demo extras (source systems, freshness, tie-out, adoption, glossary). |
| `src/catalog/data/catalog.dataset.json` | The bundle the script writes. 7 tables, 40 columns, 24 measures, 6 relationships. |
| `src/catalog/data/types.ts` | The bundle's shape (`BundleMeasure`, `BundleColumn`, and so on). |
| `src/catalog/model/build-bundle.ts` | Turns the bundle into a `CatalogModel`. |
| `src/catalog/model/types.ts` | `CatalogModel`, `MeasureMeta`, `ColumnMeta`, `TableMeta`, `RelationshipMeta`. |
| `src/catalog/enrichment/catalog.enrichment.json` | Optional curation overlay (friendly names, synonyms). Empty by default. |
| `src/queries/metadata/*.dax` | Live mode only. `INFO.VIEW.MEASURES()`, `TABLES()`, `COLUMNS()`, `RELATIONSHIPS()`. Connection alias `model` in `src/queries/metadata/index.ts`. |
| `src/hooks/use-catalog-metadata.ts` | Loads the demo bundle, or runs the live DAX queries. |

## Features

| Feature | Logic | UI | Tests |
| --- | --- | --- | --- |
| Model health | `src/catalog/model/health.ts` | `src/components/catalog/health-view.tsx` | `src/catalog/model/health.spec.ts` |
| Export, CSV and Markdown | `src/catalog/export/data-dictionary.ts`, `src/lib/export-actions.ts` | `src/components/catalog/export-menu.tsx`, palette actions in `src/pages/catalog-page.tsx` | `src/catalog/export/data-dictionary.spec.ts` |
| Path finder | `src/catalog/lineage/path-finder.ts` | `src/components/catalog/path-finder-view.tsx` | `path-finder.spec.ts`, `path-finder-view.spec.tsx` |
| Impact analysis | `src/catalog/model/impact.ts` | `src/components/catalog/impact-view.tsx`, `impact-panel.tsx` | `impact.spec.ts`, `impact-view.spec.tsx` |
| Measure DNA | `src/catalog/model/dax-parse.ts`, `lineage-graph.ts` | `src/components/catalog/built-from.tsx`, `deep-detail.tsx` (Formula) | `dax-parse.spec.ts` |
| Search | `src/catalog/search/index.ts` (minisearch) | `search-bar.tsx`, `result-list.tsx` | `search/index.spec.ts` |
| Command palette | actions in `src/pages/catalog-page.tsx` | `src/components/catalog/command-palette.tsx` | `command-palette.spec.tsx` |
| View state in the URL | `src/hooks/use-catalog-url-state.ts` | | `use-catalog-url-state.spec.ts` |
| Branding and copy | `src/app.config.ts` | | |
| Theme | `src/global.css` (light and `.dark` tokens), `src/hooks/use-theme.ts` | `src/components/ui/theme-toggle.tsx` | |

Test helpers: `tbl()`, `col()`, `meas()`, `rel()`, and `catalog()` in `src/catalog/test-fixtures.ts`.

## Agent files

The template ships none. `rayfin init` (and so `npm create @microsoft/rayfin`) adds `AGENTS.md`, a `rayfin` server in `.mcp.json` (`npx -y @microsoft/rayfin-mcp start`), and skills under `.agents/skills/` (`rayfin`, `rayfin-connectors`, `rayfin-functions`, `rayfin-storage`, `rayfin-auth-claims`, `rayfin-schema-drift`). Reinstall with `npx rayfin init ai-files install`.
