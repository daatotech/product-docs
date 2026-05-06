---
title: "Collect Data"
module: "VSME"
flow: "Reporting"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000341680-vsme-report-step-3-collect-data-for-all-data-points.md"
---

# Collect Data

## Purpose

Canonical product-behavior page for Collect Data. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [VSME report, step 3: collect data for all data points](../../99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000341680-vsme-report-step-3-collect-data-for-all-data-points.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### VSME report, step 3: collect data for all data points

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000341680-vsme-report-step-3-collect-data-for-all-data-points](https://daato.freshdesk.com/en/support/solutions/articles/103000341680-vsme-report-step-3-collect-data-for-all-data-points)

Once you have completed the preparatory process in Step 2 and set everything up, you can begin the data collection by setting a **due date** and drafting a **message** to all recipients. You can then launch the data collection, and requests (via email notifications) will be sent directly to all individuals assigned to the respective entities from which you wish to collect data. These individuals will respond to the requests, and you will receive a notification once the feedback has been submitted.

![Image](../../99-source-freshdesk/assets/articles/103000341680/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000341680/image-002.png)

**Can I still make changes to the assignments after starting data collection?**

Yes, but all ongoing queries will be stopped if step 2 is reopened. Therefore, it is important to carefully consider in this step who should be assigned and involved.

**My data providers are unable to submit the data. Why?**

Data providers must complete the data points before the response can be sent.

**What happens after the due date of my data collection has passed?**

Once the deadline has passed, the status will simply change to *"Pending (Overdue)"*. However, it is still possible to edit both the requests and the data collection.

**When are data provider answers reflected in a data point?**

In **aggregated data collections**, quantitative answers are automatically summed across all entities, and qualitative answers can be copied into the final answer field using the copy button.

In **manual data collection**, quantitative responses must be entered manually by the responsible person. Qualitative responses can be copied. The "Copy all inputs" button copies all responses and indicates which data provider submitted each response.

**What happens if I delete an entity in a running data collection?**

If user deletes an entity from the organizational structure, that entity and all the data that it has ever provided to any report will be deleted as well.

**Why do the data points shown in Step 1 and 2 differ from those in Step 3?**

In Step 1 and 2, all potential data points are displayed so users can define scope and set up data collection. In Step 3, only the relevant data points appear. Some are hidden because they depend on answers given to previous questions (for example, a “Yes” answer might trigger follow-up data points). This logic keeps Step 3 focused and easier to navigate.
