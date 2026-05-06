---
title: "Missing Emission Factor"
module: "CO2 Footprint"
flow: "Emission Factors"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/emission-factors/103000308645-didn-t-find-the-right-emission-factor.md"
---

# Missing Emission Factor

## Purpose

Canonical product-behavior page for Missing Emission Factor. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Didn't find the right emission factor?](../../99-source-freshdesk/content/co2-footprint/emission-factors/103000308645-didn-t-find-the-right-emission-factor.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Didn't find the right emission factor?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000308645-didn-t-find-the-right-emission-factor-](https://daato.freshdesk.com/en/support/solutions/articles/103000308645-didn-t-find-the-right-emission-factor-)

Daato works with the provider Climatiq to offer a broad database of emissions factors. Climatiq aggregates data from various emissions factor databases, such as BEIS, GHG Protocol, and others. Daato has established a framework agreement with Climatiq to provide all Daato customers access to this database.

While this is the best approach from Daato's perspective to provide as many emissions factors as possible, there are two reasons why it cannot always be guaranteed that you will find emissions factors for every activity:

1. **No emissions factor exists for the activity**, not only in Climatiq but in any other database as well.
2. **Climatiq and its offered databases do not include an emissions factor** for the activity, but it might be available in other databases.


### **Handling the Lack of Emissions Factors**

There are different ways to handle the issue of missing emissions factors:

- If you find or already have an emissions factor for the activity from outside Daato and Climatiq, you can manually add it to Daato.
- If you do not have an external emissions factor, you can search for activities in other regions similar to your own (e.g., search for an activity in a neighboring country) or look for similar activities in your region.

![Image](../../99-source-freshdesk/assets/articles/103000308645/image-001.png)

**Why don’t I see all the emission factors available on Climatiq?**

Climatiq is essentially an aggregator of various emission factor databases, consolidating them on a single platform. Climatiq offers different packages that customers can use. Daato utilizes the standard package. This means it does not include all databases offered by Climatiq, such as the  Ecoinvent database, which is particularly useful for product carbon footprints. Find more information on the Climatiq Data base in [this article](https://daato.freshdesk.com/a/solutions/articles/103000355103?lang=en&portalId=103000032680).


### **Why are no emission factors shown after my search?**

There are several reasons why **no emission factors** may appear after running a search. In most cases, this is related to the selected search criteria or applied filters.

**Possible reasons**

- **No matching results in the database**
  The activity you are searching for, or the filters you have applied (e.g. category, unit, region), do not return any matching emission factors in the database.
- **AI Assist is disabled**
  When **AI Assist** is enabled, additional alternative or related emission factors may be suggested.
  If AI Assist is disabled, only exact matches are shown, which can result in no results being displayed.

![Image](../../99-source-freshdesk/assets/articles/103000308645/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000308645/image-003.png)

- **Outdated or no-longer-available filters**
  Some filters, such as certain **categories or units**, no longer exist in the current Climatiq database.
  Using these filters can prevent any results from being returned.

**How often are the emission factors updated?**

Daato uploads an updated version of the emission factors every six months. However, these updates do not apply to ongoing reports but can be used for new reports.
