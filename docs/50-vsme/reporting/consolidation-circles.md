---
title: "Consolidation Circles"
module: "VSME"
flow: "Reporting"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000341501-vsme-report-step-2-2-different-consolidation-circles.md"
---

# Consolidation Circles

## Purpose

Canonical product-behavior page for Consolidation Circles. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [VSME report, step 2 (2): Different consolidation circles](../../99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000341501-vsme-report-step-2-2-different-consolidation-circles.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### VSME report, step 2 (2): Different consolidation circles

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000341501-vsme-report-step-2-2-different-consolidation-circles](https://daato.freshdesk.com/en/support/solutions/articles/103000341501-vsme-report-step-2-2-different-consolidation-circles)

A crucial feature in setting up your VSME data collection is to make use of different **consolidation circles**. What does this mean?

> Video: [Video Player](https://videos.sproutvideo.com/embed/4d91d4bb1a1de3c9c4/0bc5a30657fffcf8)

In practice, it means you can send different data points to different groups with one click after having set up the data collection.

**An example:**

Within the VSME, a company needs to provide data for a lot of environmental KPIs on the one hand, and social KPIs on the other. Let's imagine that your company has multiple subsidiaries, and those subsidiaries each have multiple different locations. Your organisational structure in EQS Sustainability Cockpit for that reason looks something like this:

![Image](../../99-source-freshdesk/assets/articles/103000341501/image-001.png)

Since you are already used to report on social KPIs, you are already collecting relevant HR numbers, e.g. number of employees, pay gap, etc., at the level of the subsidiaries, based on inputs from the locations. This means that it is not necessary to reach out to the locations for the social data, but reaching out to the subsidiaries is enough. Hence, for all data points that this applies to you select aggregate and would select subsidiaries here:

![Image](../../99-source-freshdesk/assets/articles/103000341501/image-002.png)

Let's assume that, at the same time, you have not been so active in collecting environmental data across your company yet. This means you will collect many environmental KPIs across your company for the first time and, as a result, will have to collect e.g. energy or water consumption data from not just your subsidiaries, but also your locations, so that all inputs are aggregated to one sum at group level. To do so, for all data points that this applies to you select aggregate and would select Entities / Locations here:

![Image](../../99-source-freshdesk/assets/articles/103000341501/image-003.png)
