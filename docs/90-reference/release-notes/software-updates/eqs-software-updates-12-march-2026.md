---
title: "EQS Software Updates: 12. March 2026"
module: "Reference"
flow: "Release Notes"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000395147-eqs-software-updates-12-march-2026.md"
---

# EQS Software Updates: 12. March 2026

## Purpose

Canonical product-behavior page for EQS Software Updates: 12. March 2026. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [EQS Software Updates: 12. March 2026](../../../99-source-freshdesk/content/product-and-regulatory-updates/software-updates/103000395147-eqs-software-updates-12-march-2026.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### EQS Software Updates: 12. March 2026

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000395147-eqs-software-updates-12-march-2026](https://daato.freshdesk.com/en/support/solutions/articles/103000395147-eqs-software-updates-12-march-2026)

# ![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-001.png) ![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-002.png)

![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-003.png)


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-004.png)**

Comments attached to ESRS data points are now visible directly in **Step 4 of the ESRS report**. This lets report owners and contributors review context, clarifications, and internal discussions alongside the actual data, without needing to switch screens or hunt for notes elsewhere.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-005.png)**

Each ESRS data point in the report now displays its **collaboration and aggregation status**. You can immediately see whether a value is pending input from others, already aggregated, or finalized, making it easier to track progress and understand where additional work is needed.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-006.png)**

Entity-level ESRS reports now include a dedicated **Requests** tab. This tab centralizes all data requests related to the report, so you can quickly see which stakeholders are involved, what’s outstanding, and what has been completed—streamlining collaboration across the reporting workflow.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-007.png)**

When creating new ESRS data requests, the system now provides **default request titles**. These standardized titles improve clarity and make it easier for recipients to understand what is being requested, while also helping admins and report owners keep an organized overview of many parallel requests.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-008.png)**

You can now **copy existing ESRS reports**. This allows you to reuse structures and setups—for example, from a previous reporting year or a similar entity—without having to rebuild reports from scratch. The copy flow ensures relevant configuration and content are carried over while leaving room for updates.

**![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-009.png)**

In some cases, **timeframes imported for IROs in the DMA** were not correctly reflected in the final **ESRS DMA XLSX download**, leading to inconsistencies between the configured timeframes and the export. The export now reliably includes the correct IRO timeframes, ensuring that your downloaded DMA report accurately mirrors what you see in the application.


---


# ![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-010.png)


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-011.png)**

The **Scope 2 emission factor table** in the CO₂ module was sometimes visually trimmed, cutting off part of the content and making it difficult to read all values. The table layout has been fixed so all emission factor entries are fully visible, improving readability and reducing the risk of misinterpreting emission data.

![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-012.png)


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-013.png)**

In the EU Taxonomy (EUT) module, users were **unable to copy Minimum Safeguards answers** from one activity to another, even when the flow should allow it. This has been fixed so you can again reuse existing answers for Minimum Safeguards between activities, saving time and ensuring consistent responses.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-014.png)**

For certain EU Taxonomy configurations, answering a Minimum Safeguards question could **incorrectly trigger justifications for missed questions**. The logic has been corrected so justifications are now only requested where intended by the configuration, reducing noise and keeping reviewers focused on the truly incomplete or exceptional cases.


# ![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-015.png)


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-016.png)**

In SCS, **entity managers** were unable to add suppliers to the entity they manage, even when they should have the required permissions. The permission handling has been corrected so entity managers can now properly add suppliers to their own entity, supporting smoother onboarding and maintenance of supplier records.


#### **![Image](../../../99-source-freshdesk/assets/articles/103000395147/image-017.png)**

The **supplier search input** in SCS could glitch or behave unreliably when working with large supplier datasets (for example, freezing or not updating results correctly). The search behavior has been stabilized so you can now filter and search through large supplier lists without interface glitches.
