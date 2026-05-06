---
title: "Entities"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182023-add-a-entity-to-your-reporting-structure.md"
---

# Entities

## Purpose

Entities represent the organizations, companies, sites, departments, subsidiaries, locations, or other reporting scopes that Daato reports on. They form the structure used by module workflows and data requests.

## Who Can Use It

Users with reporting structure management permission can create and edit entities broadly. Users with narrower permissions can create or edit entities only within branches they manage.

## Where To Find It

Use the **Reporting structure** button in the top global navigation. On that page, users open an entity from the hierarchy columns to view or edit its details, or use the **Add** button in the relevant hierarchy column header to create a new entity at that level.

## How It Works

An entity can be created at the top level or as a child of another entity. The maximum number of levels is configured by the environment; if not configured, the default is two levels.

When a user creates a child entity, Daato checks that the parent exists and that the user is allowed to create under that parent. When a user edits module assignments in the entity drawer, Daato checks whether the user can manage the selected module assignment for that entity or branch.

Deleting an entity marks the entity and all of its descendants as deleted. Deleted entities are excluded from normal lists.

## Cases And Rules

- Name is required and is trimmed before saving.
- Labels/categories and assignments are required arrays, even when empty.
- Parent is optional for a root entity.
- Creating a root entity requires stronger reporting structure management permission.
- Creating a child entity requires permission for the selected parent branch.
- Creating below the maximum configured depth is blocked.
- Updating an entity requires manage-all permission or manager responsibility for that entity or one of its ancestors.
- Adding new module assignments requires module-specific manage-all or manage-descendants permission.
- Existing assignments can remain even if the current user would not be allowed to create that assignment again.
- Deleting an entity emits deletion events for the entity and all descendants.

## Information Saved

An entity can store its name, parent, categories, module assignments, internal identifier, logo URL and file name, data provider user IDs, and default currency.

## Limits And Exceptions

The code uses a soft-delete flag rather than physically removing entity records. Old records can still exist in storage but are excluded from active queries.

## Implementation References

- Frontend entity drawer: `apps/frontend/src/components/Drawer/customDrawers/EntityCreationAndUpdateDrawer.tsx`
- Tree display: `apps/frontend/src/components/ReportStructure.tsx`
- API create/update/delete endpoints: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`
- Entity service and deletion cascade: `apps/api/src/app/reporting-structure/reporting-structure.service.ts`
- Entity repository soft delete: `apps/api/src/app/reporting-structure/entity.repository.ts`
- Create/update DTOs: `apps/api/src/app/reporting-structure/dto/create-entity.dto.ts`, `apps/api/src/app/reporting-structure/dto/update-entity.dto.ts`
- Entity model: `libs/model/src/reporting-structure/entity.ts`

## Source Evidence

- [Add a entity to your reporting structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182023-add-a-entity-to-your-reporting-structure.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should describe every reporting scope as an **entity** or **child entity**.

### Add a entity to your reporting structure

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000182023-add-a-entity-to-your-reporting-structure](https://daato.freshdesk.com/en/support/solutions/articles/103000182023-add-a-entity-to-your-reporting-structure)

Before being able to report on your carbon emissions for your organization, you need to populate your reporting structure with the different entities and their hierarchy.

If you are unfamiliar with how the overall reporting structure on Daato, we have everything explained here.

> Video: [HeyGen video player](https://app.heygen.com/embeds/00b0d3801e4a497582be6ed66b662232)


__________________________________________________

Once you have accessed the “Reporting structure”, you will directly see the list of entities under your parent organization. You are either able to:

- edit the details of the entity by clicking on it;
- extend each entity to access child entities by clicking on “>”;
- add a new one:

Click **Add** in the relevant entity column.

![Image](../../99-source-freshdesk/assets/articles/103000182023/image-001.png)

Once the popup window appears on the right, you can add the details of the entity you would like to add: its name, its manager and approver, its identifier, and the different categories.

![Image](../../99-source-freshdesk/assets/articles/103000182023/image-002.png)

If the people you would like to assign as a entity manager or approver are registered on your Daato instance already, you will see their email addresses appear in the dropdown. If not, you can add a new user directly from this window.

![Image](../../99-source-freshdesk/assets/articles/103000182023/image-003.png)

If you are wondering, the categories are used for analytics purposes and to help you structure your reporting in the most flexible way.

 Once all the details are specified, you can click on "Save & Close”

![Image](../../99-source-freshdesk/assets/articles/103000182023/image-004.png)

A confirmation message will appear to confirm the addition of the new entity, which you will also see added to the entity list.

![Image](../../99-source-freshdesk/assets/articles/103000182023/image-005.png)
