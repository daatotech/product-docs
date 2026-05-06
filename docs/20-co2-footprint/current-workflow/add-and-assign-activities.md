---
title: "Add And Assign Activities"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/activities/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow.md"
---

# Add And Assign Activities

## Purpose

Canonical product-behavior page for Add And Assign Activities. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [How to add and assign activities (in the new CO2 workflow)](../../99-source-freshdesk/content/co2-footprint/activities/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### How to add and assign activities (in the new CO2 workflow)

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow-](https://daato.freshdesk.com/en/support/solutions/articles/103000359199-how-to-add-and-assign-activities-in-the-new-co2-workflow-)

After creating the report and assigning scopes to each entity, the next key task is adding and assigning activities.

This step is optional, but it can greatly improve the efficiency of data collection. The main goal is to create activities in advance so that entity managers or data providers only need to enter the values. For example, if you already know which Scope 2 emissions are relevant for an entity and only need the amount of purchased energy, you can assign the activity beforehand. Once data collection is triggered, the values can then be entered at the entity or scope level.

The step can also be completed without creating any activities. In that case, entity managers or admins can add activities directly at the entity level as needed.

![Image](../../99-source-freshdesk/assets/articles/103000359199/image-001.png)

You can populate activities in two ways: The first is to select a scope and enter activities manually; the second is to use the Excel template to upload them in bulk. You can find a separate [article about adding activities via the Excel upload template](../../99-source-freshdesk/content/co2-footprint/activities/103000362242-importing-activities-through-template-in-step-2.md) on the helpdesk.

![Image](../../99-source-freshdesk/assets/articles/103000359199/image-002.png)

The activity entry offers several customization options to ensure the activities accurately reflect your operational reality. You can now name an activity freely, helping to improve both internal clarity and external audit trails. You may also add a description to indicate where the activity takes place or capture details that a short name cannot convey. Tags and the activity date are optional but provide useful context for colleagues and auditors reviewing the data. Tags can also help you analyze the data more granularly.

![Image](../../99-source-freshdesk/assets/articles/103000359199/image-003.png)

The next step is about matching your activity with an emission factor. Based on your activity name, the tool already pre-filters the database. The search engine automatically taps the full **Climatiq database**, supplying emission factors for nearly every business process, but you can easily adjust the keyword if it doesn’t return the most relevant factors. The database now stores figures from earlier years as well, so you can pick the factor that best fit your activity. You can also refine your search further by filtering the database using attributes such as region, unit, year, and more.


```
If preferred, you can allow entity managers to choose the emission factors themselves, since they often have the most accurate information. Please allow this by switching the toggle.
```

![Image](../../99-source-freshdesk/assets/articles/103000359199/image-004.png)

In the third step you assign the activity to the entities responsible for reporting it. The final step presents a summary screen where you review names, descriptions, emission factors and entity assignments. Once everything looks correct, click **Confirm** to save the activity to the report.
