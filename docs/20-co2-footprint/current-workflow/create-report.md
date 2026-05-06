---
title: "Create CO2 Report"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/co2-overview/103000359198-create-a-new-co2-report.md"
---

# Create CO2 Report

## Purpose

Canonical product-behavior page for Create CO2 Report. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Create a new CO2 report](../../99-source-freshdesk/content/co2-footprint/co2-overview/103000359198-create-a-new-co2-report.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Create a new CO2 report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000359198-create-a-new-co2-report](https://daato.freshdesk.com/en/support/solutions/articles/103000359198-create-a-new-co2-report)

After you have created a reporting structure that contains all entities required to disclose their CO₂ data, you can begin the decarbonisation workflow by setting up a new report.

In the redesigned CO₂ workflow within the EQS Sustainability Cockpit the old “Data collection” area now appears as “Reports.” From this page you can launch new reports, revisit earlier ones and export any report when needed.

![Image](../../99-source-freshdesk/assets/articles/103000359198/image-001.png)

To create a carbon-footprint report click **New report**. A dialogue opens where you choose the reporting year, decide whether to copy data from an earlier report and set the reporting period. The option to add emission factors manually has been moved to a later step, after you select activities, to make the process more intuitive.

![Image](../../99-source-freshdesk/assets/articles/103000359198/image-002.png)

**Copy values from existing report:**

If you select and **Copy values from existing report**, the system duplicates relevant information from a prior report. For example, if last year you assigned a child entity to a particular scope category and want the same setup this year, this feature applies the assignment automatically so you do not have to repeat it inside every category. If you have no previous reports, you can skip this step and use it in the next cycle.

The copy function also brings in last year’s activities. Because emission factors may be updated between reporting periods. The data versioning of an emission factor is indicated in the emission factor details, please make sure to replace the emission factor accordingly; a separate [helpdesk article](../../99-source-freshdesk/content/co2-footprint/activities/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow.md)explains that step in detail.

Click **Create** and the new report appears immediately, ready for you to continue with the CO₂-footprinting process!
