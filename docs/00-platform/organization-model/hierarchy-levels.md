---
title: "Hierarchy Levels"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312712-add-more-levels-to-the-reporting-structure.md"
---

# Hierarchy Levels

## Purpose

Hierarchy levels define how many layers the reporting structure has and what those layers are called in the interface.

## Who Can Use It

Users with reporting structure management permission can update level metadata. Other users can see the level names when viewing the structure.

## Where To Find It

Use the **Reporting structure** button in the top global navigation. Level names are shown as the headings of the hierarchy columns. Users with the required management permission can rename a level from the column heading.

## How It Works

The backend builds the reporting structure by grouping entities by parent-child relationships. It then returns one list per level. If the organization has custom metadata for a level, that name is used; otherwise the fallback names are `Level 1`, `Level 2`, and so on.

The maximum number of levels is controlled by the `MAX_REPORTING_STRUCTURE_LEVELS` environment setting. If it is not set, the default is two levels.

## Cases And Rules

- Level names can be translated text.
- Level metadata can disable assignment positions for that level.
- The valid positions are manager, approver, and reporter.
- Creating an entity below the configured maximum depth is rejected.
- The frontend displays entities level by level and opens child levels only when the parent is selected.

## Information Saved

Level metadata is saved on the organization. Each metadata entry can have an ID, a translated name, and a list of disabled positions.

## Limits And Exceptions

Changing a level name does not move entities. Moving or reorganizing entities is controlled by entity parent relationships, not by the level metadata itself.

## Implementation References

- Frontend reporting structure page: `apps/frontend/src/app/routes/ReportingStructure/index.tsx`
- Level display: `apps/frontend/src/components/ReportStructure.tsx`
- Metadata update endpoint: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`
- Level mapping and maximum-level logic: `apps/api/src/app/reporting-structure/reporting-structure.service.ts`
- Metadata DTO: `apps/api/src/app/reporting-structure/dto/update-reporting-structure-metadata.dto.ts`
- Organization schema: `apps/api/src/app/organizations/organization.schema.ts`

## Source Evidence

- [Add more levels to the reporting structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312712-add-more-levels-to-the-reporting-structure.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should use **entity** and **child entity**.

### Add more levels to the reporting structure

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312712-add-more-levels-to-the-reporting-structure](https://daato.freshdesk.com/en/support/solutions/articles/103000312712-add-more-levels-to-the-reporting-structure)

The standard view of the reporting structure is a hierarchy with the parent organization or headquarters, the entities below it, for example subsidiaries, and further child entities such as locations where needed.

**If you require additional levels in the organizational structure, please contact our Customer Success team.**
