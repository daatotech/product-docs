# Repo Map

Source repo: `/Users/emiltomczuk/Projects/core`

## Workspace

The repo is an Nx workspace. Main scripts are run through root `package.json` and per-app `project.json` files.

Important top-level folders:

- `apps/api`: NestJS API application.
- `apps/core`: NestJS Core configuration service.
- `apps/frontend`: React frontend application.
- `apps/frontend-e2e`: frontend end-to-end tests.
- `libs/data-access`: Core service DTOs and Mongoose-related schemas.
- `libs/helpers`: shared product constants, permissions, module names, and helper logic.
- `libs/model`: shared TypeScript domain models used across apps.
- `infrastructure`: Terraform stacks and reusable modules.
- `proxy`: local/proxy related configuration.
- `docs`: repo-local engineering docs, separate from this product wiki.

Folders to ignore for feature analysis:

- `node_modules`
- `dist`
- `storybook-static`
- `coverage`
- generated caches and build outputs

## Application Entry Points

Frontend:

- `apps/frontend/project.json`: Nx build/serve/test/storybook config.
- `apps/frontend/src/main.tsx`: route tree, auth guards, i18n bootstrap, context providers around module routes.
- `apps/frontend/src/app/app.tsx`: authenticated application shell, navigation, global providers.
- `apps/frontend/src/hooks/useApi.ts`: Axios wrapper used by frontend code to call the API.
- `apps/frontend/src/constants.ts`: API base URL and Keycloak realm derivation.

API:

- `apps/api/project.json`: Nx build/serve/test/deploy config.
- `apps/api/src/app.ts`: Nest bootstrap entry.
- `apps/api/src/app/app.module.ts`: imports all product modules, Mongo connections, Bull, schedulers, middleware, interceptors.
- `apps/api/src/app/common`: decorators, guards, middleware, interceptors, events, validation, file helpers.
- `apps/api/src/migrations`: API data migrations. These are very useful when reconstructing historic or edge-case behaviour.

Core service:

- `apps/core/project.json`: Nx build/serve/test config.
- `apps/core/src/main.ts`: Nest bootstrap entry.
- `apps/core/src/app/app.module.ts`: Core root module.
- `apps/core/src/app/app.module.dependencies.ts`: Core service module list and global guards.
- `apps/core/src/config`, `framework`, `global`, `client`, `module`, `backend`: main config domains.
- `apps/core/src/migrations` and `apps/core/src/migrations-data`: Core config migrations and seed data.

Infrastructure:

- `infrastructure/project.json`: Nx wrapper for Terraform `up` and `down`.
- `infrastructure/stacks`: environment stacks.
- `infrastructure/modules`: reusable Terraform modules.

## Shared Libraries

`libs/model` is the best starting point for data shape:

- `libs/model/src/esrs`: double materiality, disclosure reporting, ESRS settings, analytics, stakeholder surveys.
- `libs/model/src/decarbonisation-v2`: current CO2 report/activity/reduction-plan models.
- `libs/model/src/decarbonisation`: legacy CO2 workflow models.
- `libs/model/src/taxonomy`: EU Taxonomy models.
- `libs/model/src/risk`, `suppliers`, `incidents`, `own-bussiness`: supply chain sustainability models.
- `libs/model/src/vsme`: VSME reporting and settings models.
- `libs/model/src/request`, `reports`, `data-collection-workflows`, `workflows`: cross-module request/report/workflow primitives.
- `libs/model/src/core`: Core service contracts.

`libs/helpers` is the best starting point for shared product rules:

- `permissions.ts`: permission names and role-to-permission mapping.
- `module-name.ts`: short names used for module availability and route gating.
- `org-module-config-names.ts`, `global-configs.ts`, `placeholder-config.ts`: config naming and fallback patterns.
- `module-workflow-path.ts`: report/workflow routing helpers.
- `report-types.ts`, `feature-name.ts`, `queue-name.ts`: cross-module constants.
- `esrs-*`, `vsme-dashboard.ts`, `emission-dashboard.ts`, `scs-*`: domain-specific helper constants.

`libs/data-access` is mostly Core-facing DTO/schema material:

- client, backend, framework, config, module, message, and translated text DTOs.
- Core config schemas such as `config-base.schema.ts` and `config.schema.ts`.
