---
title: "Platform Overview"
module: "Platform"
flow: ""
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Platform Overview

## Purpose

The platform layer contains the features that are shared by all Daato modules: login, user access, account roles, the reporting structure, data requests, email preferences, and common import/export handling.

These features decide who can enter the product, what each user can see or change, how module responsibilities are assigned across entities, and how users ask each other for data.

## Main Areas

- Access and identity: login, saved user profile data, language handling, account roles, permissions, and user management.
- Organization model: the reporting structure, entities, child entities, hierarchy levels, categories, identifiers, logos, data providers, and module-specific assignments.
- Data requests: creating requests, answering them, reviewing answers, asking for changes, rejecting or cancelling requests, reminders, recurring requests, and collaboration requests.
- Notifications and email: personal email toggles and request-related email delivery.
- Imports and exports: shared upload/download building blocks plus module-specific Excel import and export flows.

## How Platform Features Fit Together

Users sign in through Keycloak. The signed-in user receives account roles and permissions. The frontend uses those permissions to show or hide navigation buttons and actions, while the API checks permissions again for sensitive operations such as managing users, editing entities, assigning module responsibilities, or triggering scheduler debug actions.

The reporting structure is the central organization model. It stores entities in a parent-child tree and uses assignments to connect users to entities in specific modules. Data requests then use reports, pages, selected data points, assigned entities, and selected contributors to send work to the right person.

Email notifications are mostly event driven. Request creation, request answers, requested changes, cancellations, rejections, recurring request scheduling, and tagged comments can trigger messages. A user's email settings can turn many of these messages off, but missing settings are treated as enabled.

## Current Boundaries

This section documents shared platform behavior only. Module-specific details, such as ESRS disclosure rules, CO2 activity calculations, supplier risk logic, EU Taxonomy calculations, or VSME reporting behavior, belong in the module sections.

Some messaging and invitation delivery is delegated to external services. The local repository shows when the platform asks for a message to be sent, but not every template or delivery detail lives in this codebase.

## Implementation References

- Frontend routes and guards: `apps/frontend/src/main.tsx`
- Login and authentication state: `apps/frontend/src/context/KeycloakContext.tsx`, `apps/frontend/src/hooks/useKeycloak.ts`, `apps/frontend/src/hooks/useApi.ts`
- Permission mapping: `libs/helpers/src/lib/permissions.ts`
- User management API: `apps/api/src/app/users/*`
- Reporting structure API: `apps/api/src/app/reporting-structure/*`
- Request API and lifecycle: `apps/api/src/app/request/*`, `libs/model/src/request/request.ts`
- Mail and email settings: `apps/api/src/app/mail/*`, `apps/frontend/src/app/routes/Profile/EmailSettings.tsx`
- Shared uploads: `apps/api/src/app/uploads/*`

## Source Evidence

- No Freshdesk source article mapped yet.
