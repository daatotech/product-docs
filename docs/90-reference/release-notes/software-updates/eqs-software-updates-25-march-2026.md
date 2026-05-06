---
title: "EQS Software Updates: 25. March 2026"
module: "Reference"
flow: "Release Notes"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000396660-eqs-software-updates-25-march-2026.md"
---

# EQS Software Updates: 25. March 2026

## Purpose

Canonical product-behavior page for EQS Software Updates: 25. March 2026. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [EQS Software Updates: 25. March 2026](../../../99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000396660-eqs-software-updates-25-march-2026.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### EQS Software Updates: 25. March 2026

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000396660-eqs-software-updates-25-march-2026](https://daato.freshdesk.com/en/support/solutions/articles/103000396660-eqs-software-updates-25-march-2026)

# ![Image](../../../99-source-freshdesk/assets/articles/103000396660/image-001.png) ![Image](../../../99-source-freshdesk/assets/articles/103000396660/image-002.png)

![Image](../../../99-source-freshdesk/assets/articles/103000396660/image-003.png)


#### **ESRS versions and version-aware ESRS/DMA/GA reports**

Introduced a new concept of **ESRS versions** and applied it across ESRS, DMA and GA reports. Each version now has its own data collection configs, DR/DP definitions, IRO assessment configs and rules for mapping severity to disclosures.

When creating ESRS, DMA or GA reports, users now select an **ESRS version**, and all related options (base year for comparison, copy-from report, Double Materiality imports, Gap Analysis imports, etc.) are constrained to that version. This enables customers to work with multiple ESRS versions in parallel while keeping reports and data fully consistent across versions.


---


#### **DMA – Manual IRO assessment history in Step 3**

Added proper **history tracking and visibility** for manual IRO assessment changes in **Step 3 of DMA**. Users can now see the evolution of manual assessments and justifications in the history, closing the audit-trail gap between Step 3 and the final DMA step.


---


#### **DMA – Bulk update of Manual Assessment fixed**

Fixed an issue where bulk updating the **Manual Assessment** for IROs in the **Social** and **Governance** categories failed with a server error. Users can now reliably update manual assessments in bulk in Step 3.


---

![Image](../../../99-source-freshdesk/assets/articles/103000396660/image-004.png)


#### **EU Taxonomy – Data requests show related activity name**

Improved transparency of **EU Taxonomy (EUT) data requests** by including the **related activity name and number** in request views for both sender and receiver. This makes it clear which activity each request refers to and reduces confusion when working with multiple activities.
