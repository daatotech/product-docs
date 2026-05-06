---
title: "Child Entities"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182030-add-a-unit-to-your-reporting-structure.md"
---

# Child Entities

## Purpose

Child entities are entities that sit below another entity in the reporting structure. Daato does not store a separate lower-level entity type; every reporting scope is an entity, and hierarchy is defined by parent-child relationships.

## Who Can Use It

Users who can view the relevant branch can see its child entities. Users who can manage the relevant branch can create, edit, assign, or delete child entities under that branch.

## Where To Find It

Use the **Reporting structure** button in the top global navigation. Child entities appear in the next hierarchy column after a parent entity is opened. To create one, open the parent level and use the **Add** button in the next hierarchy column.

## How It Works

When a user opens an entity, Daato shows the child entities at the next level. Child entities behave like all other entities: they can have names, categories, assignments, identifiers, logos, data providers, and further children if the configured maximum depth allows it.

## Cases And Rules

- A child entity is created by saving an entity with a `parentID`.
- A child entity can itself be a parent if the maximum depth allows more levels.
- Deleting a parent marks all child entities as deleted as well.
- User visibility for child entities follows the same list-all, assigned-branch, and descendant rules as the rest of the reporting structure.
- Module assignments on child entities are checked with the same manage-all and manage-descendants rules as root entities.

## Information Saved

Child entities use the same stored fields as root entities. The parent-child relationship is defined by the parent ID.

## Limits And Exceptions

Because Daato does not store a separate lower-level entity object, module docs should avoid implying that the API has separate records for different hierarchy levels. They are different levels of the same entity model.

## Implementation References

- Frontend tree display: `apps/frontend/src/components/ReportStructure.tsx`
- Entity create/edit drawer: `apps/frontend/src/components/Drawer/customDrawers/EntityCreationAndUpdateDrawer.tsx`
- API entity create/update/delete: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`
- Tree building and level lookup: `apps/api/src/app/reporting-structure/reporting-structure.service.ts`
- Entity model: `libs/model/src/reporting-structure/entity.ts`

## Source Evidence

- [Legacy source article for adding child entities](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182030-add-a-unit-to-your-reporting-structure.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should use **child entity**.

### Add a child entity to your Reporting Structure

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000182030-add-a-unit-to-your-reporting-structure](https://daato.freshdesk.com/en/support/solutions/articles/103000182030-add-a-unit-to-your-reporting-structure)

From your Reporting structure, you can extend the list of child entities within an entity by clicking on “>”. You are either able to:

- edit the details of the child entity by clicking on it;
- add a new child entity.

Bear in mind that a child entity may describe any reporting scope that falls under another entity: usually locations such as offices or manufacturing plants. This largely depends on the context of your organization.

![Image](../../99-source-freshdesk/assets/articles/103000182030/image-001.png)

Click **Add** in the extended child-entity column. Provide the name of the entity and the relevant module responsibilities.

For your information, specifying an entity manager is optional. If you would like to take care of the reporting yourself, you can leave that assignment empty.

![Image](../../99-source-freshdesk/assets/articles/103000182030/image-002.png)

A confirmation message will appear to confirm the addition of the new child entity, which you will also see added to the hierarchy.

![Image](../../99-source-freshdesk/assets/articles/103000182030/image-003.png)
