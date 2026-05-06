---
title: "Entity Categories"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312710-categories-in-the-reporting-structure.md"
---

# Entity Categories

## Purpose

Entity categories are labels used to group and filter entities. They help customers organize the reporting structure beyond the strict parent-child hierarchy.

## Who Can Use It

Users who can edit an entity can edit its categories. Users who can view the reporting structure can see categories when the category display is enabled.

## How It Works

Categories are stored as text labels on each entity. The reporting structure API can return the distinct list of labels used across active entities. The frontend can switch into a category-based view where entities are grouped by label.

## Cases And Rules

- One entity can have multiple categories.
- Empty category values are filtered out before saving in the frontend.
- Categories are stored directly on the entity, not in a separate category object.
- The category list is built from non-deleted entities only.
- In category view, the frontend resets the normal opened-entity state because category grouping is separate from hierarchy navigation.

## Information Saved

Categories are saved in the entity `labels` field as an array of strings.

## Limits And Exceptions

Because categories are free-text labels, the same concept can be duplicated if users enter slightly different spellings. The current implementation does not show a separate category management catalog.

## Implementation References

- Frontend entity drawer category handling: `apps/frontend/src/components/Drawer/customDrawers/EntityCreationAndUpdateDrawer.tsx`
- Category display in structure: `apps/frontend/src/components/ReportStructure.tsx`
- Category endpoint: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`
- Category repository query: `apps/api/src/app/reporting-structure/entity.repository.ts`
- Entity model: `libs/model/src/reporting-structure/entity.ts`

## Source Evidence

- [Categories in the reporting structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312710-categories-in-the-reporting-structure.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should use **entity**.

### Categories in the reporting structure

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312710-categories-in-the-reporting-structure](https://daato.freshdesk.com/en/support/solutions/articles/103000312710-categories-in-the-reporting-structure)

You can add custom categories to your reporting structure in order to organize and filter your entities, for example subsidiaries, locations, or other reporting scopes. Example: if you want to categorize locations by country, this is possible.

To create a new category, open the entity and create new categories via the **Categories** field. If you have already created the categories, you can also assign them to existing entities.

![Image](../../99-source-freshdesk/assets/articles/103000312710/image-001.png)

You will then see the categories displayed in the organizational structure. In various modules, e.g., the CO2 module, you can also filter based on these categories.

![Image](../../99-source-freshdesk/assets/articles/103000312710/image-002.png)
