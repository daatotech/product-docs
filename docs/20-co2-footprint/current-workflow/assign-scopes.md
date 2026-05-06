---
title: "Assign Scopes"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/scopes/103000359200-how-to-assign-scopes-in-the-new-co2-workflow.md"
---

# Assign Scopes

## Purpose

Canonical product-behavior page for Assign Scopes. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

## User Roles And Permissions

To be enriched from the codebase.

## Entry Points

To be enriched from the codebase.

## Main User Flow

To be enriched from the codebase.

## System Behavior

To be enriched from the codebase.

## Data Model

To be enriched from the codebase.

## States And Statuses

To be enriched from the codebase.

## Validation And Error Handling

To be enriched from the codebase.

## Imports, Exports, And Integrations

To be enriched from the codebase.

## Notifications

To be enriched from the codebase.

## Edge Cases

To be enriched from the codebase.

## Source Evidence

- [How to assign scopes (in the new CO2 workflow)](../../99-source-freshdesk/content/co2-footprint/scopes/103000359200-how-to-assign-scopes-in-the-new-co2-workflow.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### How to assign scopes (in the new CO2 workflow)

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000359200-how-to-assign-scopes-in-the-new-co2-workflow-](https://daato.freshdesk.com/en/support/solutions/articles/103000359200-how-to-assign-scopes-in-the-new-co2-workflow-)

The redesigned CO₂-Footprinting module guides you through four clear stages, and the first is **Assign scopes**. This is an optional step.


![Image](../../99-source-freshdesk/assets/articles/103000359200/image-001.png)

Scopes are the boundaries that classify where greenhouse-gas emissions originate in relation to your organisation’s activities and they help you understand how directly each source is tied to your operations.

Inside the EQS Sustainability Cockpit you can allocate every scope and sub-scope to the individual entities in your reporting structure. By default, all scopes are assigned to all entities, which means that when data collection begins, every entity will be able to report on all scopes and their categories.

![Image](../../99-source-freshdesk/assets/articles/103000359200/image-002.png)

If you want to exclude certain data, you can unassign an entire scope across all entities. For example, you might decide not to include Scope 3 emissions in a report. In that case, unassigning Scope 3 ensures it will not appear in data collection or reporting results. You can reassign the scope later if needed.

This can be done for every single scope and scope category. You can do so by following these steps:

Open the report you want to work on and click "**Assign" scope**, for example Scope 1.


![Image](../../99-source-freshdesk/assets/articles/103000359200/image-003.png)

All entity toggles are switched on by default to prevent accidental omissions. If you already know that certain entities do not report under this scope, turn their toggles off and click **Confirm**. You can do this for a single entity of a group of entities at once.

![Image](../../99-source-freshdesk/assets/articles/103000359200/image-004.png)


![Image](../../99-source-freshdesk/assets/articles/103000359200/image-005.png)

When you exclude an entity, the system asks for an optional justification. Enter a short note explaining why the entity is not included, for example, *“No combustion sources on site.”* If you prefer, you can close the popup without entering a justification.

![Image](../../99-source-freshdesk/assets/articles/103000359200/image-006.png)

Once a scope is switched off for an entity the corresponding entity managers will no longer be able to add activities under that scope, ensuring the data remains consistent with the boundaries you have defined.

The next step in the data collection setup is about assigning activites to entities. You can also find an [article on this 2nd step](../../99-source-freshdesk/content/co2-footprint/activities/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow.md) on the helpdesk.
