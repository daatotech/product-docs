---
title: "Roles And Permissions"
module: "Platform"
flow: "Access And Identity"
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Roles And Permissions

## Purpose

Roles and permissions decide what a user can see and what they can change. Account roles are assigned in user management. Entity-specific module responsibilities are assigned in the reporting structure.

## Who Can Use It

Admins can manage users broadly. Module managers can manage the areas covered by their modules. Entity managers, approvers, and reporters work only with the entities and modules assigned to them in the reporting structure. Data providers have limited access focused on answering requests.

## How It Works

Daato stores account roles in the identity system and maps those roles to permissions in the application. In the **Users** drawer, admins choose a role assignment mode: **Admin**, **Auditor**, **Data provider**, or **Module Specific**. **Module Specific** opens a module-by-module role table for the enabled modules. Internally, permissions are combined from the roles and module responsibilities assigned to the user.

Permissions are used in two ways. The frontend uses them to decide which pages, buttons, and actions to show. The API uses them again for protected operations, such as editing the reporting structure or managing users.

Entity-specific responsibilities are more specific than global roles. For example, a module manager can usually manage a whole module, while an entity manager can work with assigned entities or descendants of assigned entities, depending on the permission.

## Main Role Families

- Admin: broad access and management across the product.
- Auditor: broad read access, with limited collaboration such as comments and files, but without normal change rights.
- Data provider or isolated contributor: limited access, mainly to answer assigned requests.
- Group manager and subsidiary manager: organization-level management roles.
- Module managers: users responsible for a module such as ESRS, VSME, EU Taxonomy, SCDD, ESG, or Decarbonization.
- Entity managers, approvers, and reporters: users assigned to specific entities and module positions from the reporting structure.
- Consulting client roles: specialized access for consulting-client reporting flows.

## Cases And Rules

- The **Users** button in the top global navigation is shown only to users with user access permission.
- Changing roles and deleting users require manage-all user permission.
- The **Reporting structure** button in the top global navigation is shown only to users with reporting structure access permission.
- Creating root-level entities requires stronger reporting structure management permission than creating a child under a managed branch.
- Module-specific assignments require module-specific role management permissions.
- Some permissions apply to all entities; others apply only to descendant entities under a user's managed branch.
- Isolated contributors are excluded from the general user list by default and are handled through special request/contributor flows.
- Deleted or missing users are filtered out of valid reporting structure assignment counts.

## Information Saved

Account roles are stored in Keycloak. Entity assignments are stored on reporting structure entities with a user ID, module, and position. User-specific table preferences are stored separately as user settings.

## Limits And Exceptions

Role names in code are partly historical. Some permissions refer to old module names such as ESG, SCS, or decarbonisation. The docs should describe user-facing meaning, not internal naming.

## Implementation References

- Role and permission mapping: `libs/helpers/src/lib/permissions.ts`
- Route permission checks: `apps/frontend/src/main.tsx`, `apps/frontend/src/components/ProtectedRoute.tsx`
- User management screen: `apps/frontend/src/app/routes/User.tsx`
- Reporting structure permission handling: `apps/frontend/src/app/routes/ReportingStructure/index.tsx`, `apps/frontend/src/components/ReportStructure.tsx`
- API permission checks for users: `apps/api/src/app/users/users.controller.ts`, `apps/api/src/app/common/functions/allowed-to-manage-role.ts`
- API permission checks for entities: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`

## Source Evidence

- No Freshdesk source article mapped yet.
