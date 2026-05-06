---
title: "Legacy Add Activities"
module: "CO2 Footprint"
flow: "Legacy Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/old-flow/103000311238-how-to-add-activities.md"
---

# Legacy Add Activities

## Purpose

Canonical product-behavior page for Legacy Add Activities. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [How to add activities](../../99-source-freshdesk/content/co2-footprint/old-flow/103000311238-how-to-add-activities.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### How to add activities

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000311238-how-to-add-activities](https://daato.freshdesk.com/en/support/solutions/articles/103000311238-how-to-add-activities)

To calculate the CO2 emissions of your actions as a company, you or the managers of the respective entities in your organization must enter or upload your activities on our platform. Daato then automatically multiplies these by emission factors to calculate the emissions of the activity.

To add activities, click on "Add activity". There are then three options:

**1. Smart search**

If you select "Add with smart search", a pop-up window will open. Using our "Smart Search" you can then search for exactly the activity that is relevant to you and further filter the search results using the advanced search options. Daato then suggests relevant emission factors.

This is how it works:

Click on Add activity:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-001.png)

Describe activity (in German or English):

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-002.png)

Option to use the advanced search options, e.g. sector, category, region, unit:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-003.png)

Select the activity:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-004.png)

Enter consumption/value, scope and unit (e.g. 25km journey by car):

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-005.png)

You will then receive the calculated emissions in kg CO2 eq:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-006.png)

**2. Add your own activity**

If you want to enter activities for which you already have an emission factor, for example from an electricity bill with a specified emission factor, proceed as follows:

Click on "Add your own activity".

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-007.png)

Describe activity, select measurement type, enter value, select unit, enter emission factor:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-008.png)

Enter date, document tag and comments if necessary:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-009.png)

This is what it looks like when an activity has been entered:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-010.png)

**3. Import dataAttention!** This function is currently not available when adding [standard activities](https://daato.freshdesk.com/de/support/solutions/articles/103000182062-erstellen-einer-neuen-co2-bilanz) but only when entering data at the entity level.

In addition to the options mentioned, you can also upload activities directly to Daato, with or without an emission factor. To do this, first click on "Import file":

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-011.png)

You can now download a template in which you can enter data and then upload the document again.

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-012.png)

The document works as follows:

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-013.png)

There is only one mandatory entry, namely the name of the activity; the remaining activities can, but do not have to, be entered in order to make the upload possible.

If you already have activities, possibly with your own emission factors, you can fill them all in and upload them.

If, however, you do not have your own emission factors and want to use Daato's emission factor database, download the list of activities, search for the relevant activities, enter them in your list, add the relevant values and upload them again.

![Image](../../99-source-freshdesk/assets/articles/103000311238/image-014.png)
