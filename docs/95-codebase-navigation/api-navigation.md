# API Navigation

API source: `apps/api/src`

## Runtime Shape

The API is a NestJS application. `apps/api/src/app/app.module.ts` is the module registry and bootstraps:

- default MongoDB connection from `DB_URL`.
- second MongoDB connection named `core`, using the same `DB_URL` with `dbName: 'core'`.
- Bull queue integration through Redis.
- scheduled jobs through `ScheduleModule`.
- domain events through `EventEmitterModule`.
- request-scoped user context through `nestjs-cls` and `UserContextInterceptor`.
- global middleware:
  - JSON body parser with shared size limit.
  - `ValidateJWTMiddleware`.
  - `TagRequestIdMiddleware`.

API modules normally follow this pattern:

- `*.controller.ts`: HTTP route layer.
- `*.service.ts`: business logic and cross-domain orchestration.
- `*.schema.ts`: Mongoose persistence model.
- `*.module.ts`: Nest module wiring.
- `dto` folders where request/response DTOs are more complex.

## Cross-Cutting Folders

- `common/decorator`: auth, organization, user, SCS access decorators.
- `common/guard`: permission guard.
- `common/middleware`: JWT validation, organization validation, Core REST bridge middleware.
- `common/interceptors`: user context.
- `common/events`: event classes for datapoints, requests, reports, reduction plan, entities, users.
- `common/functions`: environment helpers, file upload, S3/Azure helpers, mail sending, translation utilities.
- `common/validation`: custom validators.
- `utils/redis.ts`: Redis/Bull configuration.
- `migrations`: historical data transformations and seed/backfill logic.

## Controller Inventory

Platform and shared:

- `organization`: organization data and metadata.
- `users`: user listing, settings, profile, role changes, password actions.
- `reporting-structure`: entities, hierarchy, entity assignment.
- `request`: internal and external data request lifecycle.
- `reports`: universal report operations.
- `data-collection-workflows`: workflow setup and status.
- `workflows`: cross-module workflow lookup for ESRS, EU Taxonomy, decarbonization, and VSME.
- `mail`: email and email setting behaviour.
- `uploads`, `s3`: file upload and signed URL handling.
- `cache`, `search`, `bulk-job`, `notifications`, `services`, `audit`, `future`, `generate`, `measurement-types`, `config`, `core-rest-bridge`.

ESRS:

- `esrs/double-materiality`
- `esrs/double-materiality-value-chain`
- `esrs/stakeholder`
- `esrs/disclosure-reporting`
- `esrs/module-settings`
- `esrs/analytics`
- `esrs/group-level-target`
- `esrs/versions`

CO2 Footprint and Reduction Planner:

- `decarbonisation-v2`: current CO2 reporting flow.
- `decarbonisation`: legacy CO2 flow.
- `emission-factors-versions`: emission factor versions.
- `reduction-plan`
- `reduction-plan/target`
- `reduction-plan/scenario`
- `reduction-plan/measures`
- `reduction-plan/carbon-price`

EU Taxonomy:

- `eu-taxonomy`
- `eu-taxonomy-transaction`
- `eu-financial-information`
- `project-group`
- `account-standard`
- `industry-code-standard`

Supply Chain Sustainability:

- `supplier`
- `risk`
- `incidents`
- `grievances`
- `own-bussiness`

VSME:

- `vsme/disclosure-reporting`
- `vsme/module-settings`
- `vsme/analytics`
- `vsme/group-level-target`

Custom and legacy ESG:

- `esg`
- `custom-reporting/data-collection`
- `custom-reporting/kpi`
- `consulting-client`

## Data And Behaviour Clues

When reconstructing a feature:

- Start at the controller endpoint matching the frontend API URL.
- Read the controller method signature for DTOs, guards, query params, and request context.
- Follow into the service for business rules.
- Open related schemas to understand persistence shape and defaults.
- Open related `libs/model` files to understand shared contracts used by frontend and API.
- Search migrations for the same schema/model names. Migrations often reveal legacy fields, renamed concepts, backfills, and important exceptions.

## Important API-Core Link

The API imports `CoreModule` and starts `CoreSyncService` on application bootstrap. `CoreSyncService` calls `CoreService.refresh()` after Redis health check. This means product configs from Core may be cached or mirrored into API state before feature logic runs.

Relevant files:

- `apps/api/src/app/core/core.service.ts`
- `apps/api/src/app/core/core-sync.service.ts`
- `apps/api/src/app/core/core-rest-bridge.service.ts`
- `apps/api/src/app/config/core-latest-config.schema.ts`
- `apps/api/src/app/config/config.service.ts`

For questionnaire-driven behaviour, do not stop at the API domain service. Check whether the data comes from Core configs or global configs.
