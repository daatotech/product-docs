# Codebase Navigation

This section maps the `~/Projects/core` repository so future feature documentation can move from product concepts to implementation quickly.

The source repo is an Nx monorepo containing the frontend, API, Core config service, shared libraries, end-to-end tests, and Terraform infrastructure. This is navigation documentation only: it does not yet describe detailed feature behaviour.

## Documents

- [Repo Map](repo-map.md): monorepo structure, shared libraries, generated folders to ignore.
- [Frontend Navigation](frontend-navigation.md): routing, application shell, API calls, permissions, translations.
- [API Navigation](api-navigation.md): NestJS module layout, controllers, persistence, jobs, migrations.
- [Core Service Navigation](core-service-navigation.md): central configuration service, global config stores, API sync bridge.
- [Domain Feature Map](domain-feature-map.md): product module to frontend/API/Core/model file map.
- [Infrastructure Navigation](infrastructure-navigation.md): Terraform stacks, app deploy modules, Keycloak and Kubernetes.
- [Search Playbook](search-playbook.md): repeatable `rg` commands and tracing patterns for later deep dives.

## High-Level Shape

The implementation is split into three runtime applications:

- `apps/frontend`: React single-page application, with route definitions in `apps/frontend/src/main.tsx`.
- `apps/api`: NestJS backend serving product APIs, persistence, jobs, migrations, and integrations.
- `apps/core`: NestJS Core service used as a centralized configuration repository, including questionnaire and framework configuration.

Shared code is concentrated in:

- `libs/model`: shared TypeScript contracts by domain.
- `libs/helpers`: shared constants and product rules such as permissions, module names, report types, global config names, feature names, queue names, and helper logic.
- `libs/data-access`: Core service DTOs and schemas.

Generated or dependency folders should be ignored during analysis: `node_modules`, `dist`, `storybook-static`, `coverage`, and other build artifacts.

## Recommended Feature-Tracing Order

1. Start from the product docs page under `docs/00-platform` through `docs/60-reduction-planner`.
2. Map the page to a module and flow in [Domain Feature Map](domain-feature-map.md).
3. Find the frontend route in `apps/frontend/src/main.tsx`, then follow the imported route component.
4. Search API calls from that component and its contexts/hooks.
5. Open the matching API controller, then service, schema, and model files.
6. If the feature is questionnaire/config driven, inspect Core service config/global endpoints and API Core sync code.
7. Check migrations for historical behaviour, especially for ESRS, CO2, VSME, and supply chain scoring.

Snapshot date: 2026-05-05.
