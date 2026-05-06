---
title: "Reporting Structure"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md"
---

# Reporting Structure

## Purpose

The reporting structure is the organization map used by Daato. It defines the entities that data belongs to and connects users to responsibilities in each module.

## Who Can Use It

Users need reporting structure access permission to open the page. What they see and what they can edit depends on their role, module permissions, and entity assignments.

## Where To Find It

Use the **Reporting structure** button in the top global navigation. Users without the required permission do not see the button and are redirected away if they try to open the page directly.

Inside the page, users can search for entities, switch **Show categories** on or off, open an entity from the hierarchy columns, or use the **Add** button in the relevant hierarchy column header to create a new entity at that level. Some permission-limited views can also show assignment-focused filters.

## How It Works

The structure is stored as a tree. Each entity can have a parent entity. The frontend displays the tree as columns by hierarchy level. Opening an entity shows the next level. The number of levels is configured per environment; if it is not configured, the code default is two levels. The first root entity is opened automatically when the page loads.

The page can also show category-based grouping. In that mode, entities are grouped by their assigned categories, and the normal opened-entity state is reset.

Assignments connect users to entities by module and position. They are edited in the entity drawer on the reporting structure page, not in user management. The drawer shows module-specific assignment sections such as **CO2-Footprinting user assignments**, **CSRD / ESRS user assignments**, **Supply Chain Sustainability user assignments**, **EU Taxonomy user assignments**, and **VSME user assignments**. The supported positions include manager, approver, and reporter, depending on the module, level metadata, and module settings.

The entity drawer also contains a **Data providers** section. These users can receive data requests for the entity. The list can include direct data providers plus users from module assignments and related parent or child entities, but data providers are not a separate organization level.

## Cases And Rules

- Users with list-all permissions can see the full structure.
- Users without list-all permissions see entities connected to them and related ancestors/descendants.
- The structure can be requested for a specific module, which narrows role-permission checks to that module.
- Manage-all permissions allow broad edits and assignments.
- Manage-descendants permissions allow edits or assignments only under a user's managed branch.
- The page only shows module assignment columns for modules enabled in the current organization metadata.
- Assignment counts ignore users who no longer exist or are not eligible for the assignment.
- Deleting an entity also deletes its descendants from normal views by marking them as deleted.

## Information Saved

Each entity stores a name, labels, assignments, optional parent, optional internal identifier, optional logo, optional data provider IDs, and optional default currency. Organization metadata stores the display name and disabled positions for each hierarchy level.

## Notifications And Side Effects

Creating and deleting entities emit entity events. The controller contains future-work notes for workflow notifications when entity assignments or entities change during active data collection workflows, so those notifications should not be documented as fully implemented here.

## Implementation References

- Frontend route: `apps/frontend/src/app/routes/ReportingStructure/index.tsx`
- Tree and column display: `apps/frontend/src/components/ReportStructure.tsx`
- Entity create/edit drawer: `apps/frontend/src/components/Drawer/customDrawers/EntityCreationAndUpdateDrawer.tsx`
- Assignment eligibility: `apps/frontend/src/utils/reportingStructureAssignmentEligibility.ts`
- API controller/service/repository: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`, `apps/api/src/app/reporting-structure/reporting-structure.service.ts`, `apps/api/src/app/reporting-structure/entity.repository.ts`
- Entity model: `libs/model/src/reporting-structure/entity.ts`

## Source Evidence

- [Understand the reporting structure tab](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should use **entity** and **child entity**.

### Understand the reporting structure tab

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000182011-understand-the-reporting-structure-tab](https://daato.freshdesk.com/en/support/solutions/articles/103000182011-understand-the-reporting-structure-tab)

Laying down your reporting structure is crucial to a proper accounting of your carbon emissions in your organization.

The default view of this company structure is a multi-level organization chart of your parent organization, its entities, and any child entities within each entity.

Entities represent legal entities that are part of your organization.

Child entities can represent locations, subsidiaries, departments, offices, manufacturing plants, or any other reporting scope below a parent entity. This depends on the context of your organization.


![Image](../../99-source-freshdesk/assets/articles/103000182011/image-001.png)

**Filter your organization structure:**
Since you have the option to add custom categories to your entity, you can also filter your company structure by them. This is a great way to filter your view by geography, product, type of business, or any other logic.

![Image](../../99-source-freshdesk/assets/articles/103000182011/image-002.png)

By clicking on “Show categories” you are able to add a level in the structure and view them by categories.

Please note that if an entity has multiple categories, it will be shown in each of them.

![Image](../../99-source-freshdesk/assets/articles/103000182011/image-003.png)

**![Image](../../99-source-freshdesk/assets/articles/103000182011/image-004.png)**

- **Does my organizational structure have to match my company's official organizational structure?** No. What is important is that the reporting structure in Daato includes all entities and child entities from which you want to collect data in any of the modules.
