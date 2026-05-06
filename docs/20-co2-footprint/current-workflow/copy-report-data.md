---
title: "Copy CO2 Report Data"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/co2-overview/103000397355-copy-data-from-an-existing-co2-report.md"
---

# Copy CO2 Report Data

## Purpose

Canonical product-behavior page for Copy CO2 Report Data. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Copy data from an existing CO2 report](../../99-source-freshdesk/content/co2-footprint/co2-overview/103000397355-copy-data-from-an-existing-co2-report.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Copy data from an existing CO2 report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000397355-copy-data-from-an-existing-co2-report](https://daato.freshdesk.com/en/support/solutions/articles/103000397355-copy-data-from-an-existing-co2-report)

When creating a new CO₂ report, you can reuse data from an existing report to reduce setup effort.


### **How it works**

When you create a new report and select an existing report, its structure, settings, and data are automatically copied into the new report.


### **What gets copied**

If you select a report, the following information will be copied into your new report:

**Scope and organization**

- The list of entities from Step 1 (scopes)
- Activities along with their associated entities from Step 2

**Emission factors**

- All activities are linked to the **current emission factors from the default database**
- Values are not carried over as fixed references but are reconnected to the currently valid emission factors

**Data collection**

- The full data collection workflow
- A separate entity report is created for each entity, including all associated data

**Entity reports**

- All reported activities and data are copied
- Emission factors are again linked to the current values from the default database


### **What is reset**

Some elements are intentionally reset to ensure the new report can be properly reviewed and completed:

- All entity reports are set to the **initial status (e.g. draft)**
- The overall data collection status is reset
- The entire report is reset to the starting state


### **Tracking**

After copying, two independent reports exist:

- The original report remains unchanged
- The new report contains a separate copy of all relevant data and structure
