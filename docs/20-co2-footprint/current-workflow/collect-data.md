---
title: "Collect CO2 Data"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/data-collection/103000359202-how-to-collect-data-in-the-new-co2-workflow.md"
---

# Collect CO2 Data

## Purpose

Canonical product-behavior page for Collect CO2 Data. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [How to collect data (in the new CO2 workflow)](../../99-source-freshdesk/content/co2-footprint/data-collection/103000359202-how-to-collect-data-in-the-new-co2-workflow.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### How to collect data (in the new CO2 workflow)

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000359202-how-to-collect-data-in-the-new-co2-workflow-](https://daato.freshdesk.com/en/support/solutions/articles/103000359202-how-to-collect-data-in-the-new-co2-workflow-)

Once you have assigned scopes and selected relevant activities, the main procedure of collecting data can begin. Here, the admin or the module manager initiates the process by setting a deadline for data entry completion and notifying all entity managers directly from the module interface.


![Image](../../99-source-freshdesk/assets/articles/103000359202/image-001.png)

Once data collection is initiated, all entity managers will be promptly notified via email, informing them that they can begin entering data for their respective entities. They will be able to enter activity and emissions data for Scope 1, 2, and 3 categories assigned to them. If specific activities have been pre-assigned, they can input values for those activities and select appropriate emission factors from the database to match.

![Image](../../99-source-freshdesk/assets/articles/103000359202/image-002.png)

Each data point submitted will include a data confidence score, reflecting the quality and reliability of the information provided. Data rated as **very accurate** is based on primary sources such as invoices, meter readings, or direct measurements. **Moderately accurate** data typically relies on a combination of actual data and accepted estimation methods, such as using industry averages or partially complete datasets. **Low-confidence** data  is generally based on assumptions, generic emission factors, or unverifiable sources, and carries a higher degree of uncertainty.

This structured and transparent approach helps ensure the integrity of emissions reporting and enhances the credibility of the data, particularly for audits and sustainability certifications.

![Image](../../99-source-freshdesk/assets/articles/103000359202/image-003.png)

Users can add comments, upload supporting attachments, or request data. These actions can be performed at two levels:

**Scope level** – request data for all activities within the scope at once. To do this, select the **Request Data** button next to the Scope heading.


![Image](../../99-source-freshdesk/assets/articles/103000359202/image-004.png)


**Activity level** – request or comment on a specific data point. In this case, the data provider will only see the selected activity.

![Image](../../99-source-freshdesk/assets/articles/103000359202/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000359202/image-006.png)


Entity managers have the flexibility to choose and edit relevant emission factors directly from our database. This process is explained in detail in the following helpdesk [article](https://daato.freshdesk.com/a/solutions/articles/103000359199?lang=en&portalId=103000032680). Additionally, the module manager or admin can review the collected data at any point to quickly identify and resolve any inconsistencies or inaccuracies, ensuring the highest quality data for final reporting.

Ask ChatGPT
