---
title: "EQS-Software Updates: 22. September 2025"
module: "Reference"
flow: "Release Notes"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000365502-eqs-software-updates-22-september-2025.md"
---

# EQS-Software Updates: 22. September 2025

## Purpose

Canonical product-behavior page for EQS-Software Updates: 22. September 2025. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [EQS-Software Updates: 22. September 2025](../../../99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000365502-eqs-software-updates-22-september-2025.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### EQS-Software Updates: 22. September 2025

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000365502-eqs-software-updates-22-september-2025](https://daato.freshdesk.com/en/support/solutions/articles/103000365502-eqs-software-updates-22-september-2025)

![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-001.png)

**![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-002.png) ![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-003.png) ![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-004.png)**

In recent days, some users have received a very high number of reminder emails. The background: a feature developed at customer request, designed to **regularly remind Entity Managers and Approvers of upcoming tasks in data collection workflows**.

Until now, reminders were sent separately for each report and each entity. For users with many entities and reports, this could result in a large number of emails.

To make this more convenient, **the logic is being adjusted**. From now on, multiple reminders will be bundled into **one daily summary email**.

**Ho****w it works:**

- **Weekly reminders**: Sent to users assigned as Entity Managers for all reports that include their entity, if the entity is not marked as completed.
- **Daily reminders**: Begin 4 days before the report’s due date and continue until the entity is completed.
- **Past-due reminders**: If the entity remains incomplete after the due date, daily reminders will continue.
- **One consolidated email**: If a user is Entity Manager for multiple entities or reports, they will now receive a single summary email instead of multiple separate ones.

![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-005.png)

![Image](../../../99-source-freshdesk/assets/articles/103000365502/image-006.png)

To ensure the highest data quality, we have aligned the translations of all product names with the International Standard International Trade Classification (SITC), Revision 4. This means product names are now more precise and consistent with global standards.

**What does this mean?**

- **Linguistic Accuracy:**This update corrects inconsistencies in the translation of the products in English and German. It is a textual improvement for clarity and standardization.
- **No Impact on Risk Levels:**Please be assured that this change only affects the product names. The default risk levels associated with each product category have not been altered. Your risk assessments remain intact.
- **Automatic & Seamless:** The new translations have been automatically applied to all existing products in the system, including those already assigned to your suppliers. No action is required on your part.
