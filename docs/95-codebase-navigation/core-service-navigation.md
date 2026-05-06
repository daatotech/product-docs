# Core Service Navigation

Core source: `apps/core/src`

## Purpose

Core is the centralized configuration service. The repo README describes it as the place where client, backend, framework, config, versioned framework, and latest config concepts are managed.

For future feature documentation, Core is most important when behaviour depends on:

- questionnaire structures.
- framework versions.
- module availability.
- global reference data.
- ESRS/VSME datapoint definitions and disclosure settings.
- EU Taxonomy evaluations.
- supply chain risk configuration.

## Runtime Shape

Core is a NestJS application with MongoDB persistence. `apps/core/src/app/app.module.dependencies.ts` wires the main modules:

- `EnvModule`
- `ConfigModule`
- `ClientModule`
- `FrameworkModule`
- `AuthModule`
- `KeycloakModule`
- `BackendModule`
- `ModuleModule`
- `GlobalModule`
- `MessageModule`
- `FeaturesModule`
- `BeRestBridgeModule`
- `CureModule`

Global guards:

- `JwtAuthGuard`
- `PermissionsGuard`

## Main Controllers

- `/v1/config`: config CRUD, latest config lookup, available global config names, latest config maintenance.
- `/v1/framework`: framework CRUD, framework versions, framework-to-config assignment, available frameworks.
- `/v1/client`: client CRUD, framework/module/feature assignment, user/member/role metadata, invitations, client metadata.
- `/v1/backend`: backend registration and listing.
- `/v1/module`: module CRUD and available modules.
- `/v1/features`: feature listing.
- `/v1/global`: shared global configs, including ESRS, VSME, EU Taxonomy, SCS risk, and generic config keys.
- `/v1/cure`: CURE supplier lookup bridge.
- `/v1/info`, `/v1/whoami`: app info and auth/debug style endpoints.

## Global Config Endpoints

`apps/core/src/global/global.controller.ts` is the key file for framework/reference configuration used by feature modules. It contains explicit endpoints for:

- `risks`
- `eu-taxonomy-evaluations`
- `esrs-settings`
- `esrs-datapoint-definitions`
- `vsme-basic-datapoint-definitions`
- `vsme-basic-comprehensive-datapoint-definitions`
- `esrs-dm-iro`
- `esrs-dp-exclusion-rules`
- `esrs-disclosure-settings`
- `vsme-basic-disclosure-settings`
- `vsme-basic-comprehensive-disclosure-settings`
- `esrs-guidance`
- generic `config`

These endpoints distinguish direct administrative access from machine-to-machine backend access through permissions such as `DirectAccess` and `M2M`.

## Config And Framework Concepts

Use this mental model when tracing configurable questionnaires:

- A `config` stores a named configuration payload.
- A `latest config` points consumers to the currently active config for a name/version context.
- A `framework` groups configs and can have versions.
- A `client` can be assigned frameworks, modules, and features.
- Global configs hold shared reference data that is not owned by one client.

Likely files:

- `apps/core/src/config/config.controller.ts`
- `apps/core/src/config/config.service.ts`
- `apps/core/src/config/latest-config.service.ts`
- `apps/core/src/framework/framework.controller.ts`
- `apps/core/src/framework/framework.service.ts`
- `apps/core/src/client/client.controller.ts`
- `apps/core/src/client/client.service.ts`
- `apps/core/src/global/global.service.ts`
- `apps/core/src/global/global.schema.ts`

Shared contracts:

- `libs/model/src/core/*`
- `libs/data-access/src/lib/config*.ts`
- `libs/data-access/src/lib/framework*.ts`
- `libs/data-access/src/lib/client*.ts`

## API Consumption

The API has its own `apps/api/src/app/core` bridge and sync logic. At startup, `CoreSyncService` refreshes API-side Core data. Some feature modules may read cached Core configs through API services rather than calling Core directly.

When tracing a feature:

1. Check if frontend calls an API domain endpoint.
2. Follow API service logic.
3. Search for `CoreService`, `coreService`, config names, or global config names.
4. Inspect Core global/config/framework endpoints and shared model contracts.

## Migrations And Seed Data

Core migrations are under:

- `apps/core/src/migrations`
- `apps/core/src/migrations-data`

Known seed/reference data includes:

- `esrs-dp-exclusion-rules.json`
- `esrs-guidances.json`
- `esrs-simplified-dp-exclusion-rules.json`

API migrations also modify config-driven behaviour and should be searched alongside Core migrations.
