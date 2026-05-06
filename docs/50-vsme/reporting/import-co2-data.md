---
title: "Import CO2 Data"
module: "VSME"
flow: "Reporting"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000400319-importing-co2-data-into-a-vsme-report.md"
---

# Import CO2 Data

## Purpose

Canonical product-behavior page for Import CO2 Data. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Importing CO2 Data into a VSME report](../../99-source-freshdesk/content/vsme/vsme-data-collection-and-reporting/103000400319-importing-co2-data-into-a-vsme-report.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Importing CO2 Data into a VSME report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000400319-importing-co2-data-into-a-vsme-report](https://daato.freshdesk.com/en/support/solutions/articles/103000400319-importing-co2-data-into-a-vsme-report)

If your greenhouse gas emissions data is already available in the CO₂ module, you can import it directly into the VSME questionnaire, without manual duplication.

There are two ways to do this:

**1. During report creation**
Select **“Import data”** and choose the relevant CO₂ report.
The import will automatically be set up for all relevant data points from the selected report.

![Image](../../99-source-freshdesk/assets/articles/103000400319/image-001.png)

**2. Manually in Step 2**
Alternatively, you can configure the import in Step 2 **“Set up data collection.”**

Select **“Import”** for the relevant data points and choose the CO₂ report you want to use.
You can apply this either to individual data points or to multiple data points at once.


### ![Image](../../99-source-freshdesk/assets/articles/103000400319/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000400319/image-003.png)

The import covers all key emissions data, including:

- **Scope 1 emissions**
- **Scope 2 emissions**- location-based
  - market-based
- **Scope 3 emissions** (all relevant reported categories)
- **Total emissions** (automatically calculated from Scope 1, 2 and 3)

Using the import ensures that your emissions data is **consistent and up to date** across modules.

Benefits include:

- No duplicate data entry: reduced manual effort
- Higher data quality: fewer errors and inconsistencies
- Single source of truth: CO₂ data maintained centrally
- More efficient reporting: faster and smoother VSME process
