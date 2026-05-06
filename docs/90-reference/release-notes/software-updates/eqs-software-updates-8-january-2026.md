---
title: "EQS-Software Updates: 8. January 2026"
module: "Reference"
flow: "Release Notes"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000387547-eqs-software-updates-8-january-2026.md"
---

# EQS-Software Updates: 8. January 2026

## Purpose

Canonical product-behavior page for EQS-Software Updates: 8. January 2026. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [EQS-Software Updates: 8. January 2026](../../../99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000387547-eqs-software-updates-8-january-2026.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### EQS-Software Updates: 8. January 2026

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000387547-eqs-software-updates-8-january-2026](https://daato.freshdesk.com/en/support/solutions/articles/103000387547-eqs-software-updates-8-january-2026)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-001.png)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-002.png)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-003.png)

The “History” view on the status card of entity reports in data collection workflows shows all relevant status events. Users can now see when a report was submitted for review, completed, or reopened directly in the history drawer. This restores transparency around workflow changes and makes it easier to audit who changed a report’s status and when.

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-004.png)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-005.png)

Exports of large ESRS datapoint sets (for example, dozens of datapoints across hundreds of entities) now complete reliably without timing out.

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-006.png)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-007.png)

On the entity CO₂ report summary page, emission values are now displayed with rounding that matches the underlying calculation. Previously, some values were rounded to three decimal places but shown with an extra trailing digit (for example, showing `123.4570` instead of `123.457`), which could be confusing when checking totals. The display has been aligned so that what you see always corresponds to the actual rounded value, improving readability and trust in dashboard figures.

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-008.png)

![Image](../../../99-source-freshdesk/assets/articles/103000387547/image-009.png)

When exporting DMA reports to DOCX, the “Linked impact” and “Linked dependency” fields in the risk table now only contain information that matches the latest answer to “Is the defined risk linked to a previously identified impact or dependency?”. This prevents outdated impact/dependency texts from appearing after the link type is changed or cleared, so exported risk tables reliably reflect the current configuration of each risk.
