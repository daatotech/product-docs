---
title: "Import CO2 Data"
module: "ESRS"
flow: "Reporting"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000348866-importing-co2-data-into-an-esrs-report.md"
---

# Import CO2 Data

## Purpose

It explains CO2 data import options for ESRS datapoints that support them.

## User Roles And Permissions

Admin and ESRS module manager users can create and manage ESRS reports. ESRS reporters can access reporting and collect data. ESRS entity managers and entity approvers are assigned under **Reporting structure** and affect entity-level work. Data providers and collaborators receive request work when datapoints or entities are assigned to them.

## Entry Points

Open **Modules** > **ESRS** > **Reporting**, or use the ESRS side navigation item **Reporting**. Supporting screens are **Reporting structure** for entities and entity roles, **Users** for module roles, and **Requests** for received, sent, and all request work.

## Main User Flow

1. Open **Reporting**.
2. Select **New report** or **Create a new report**.
3. Choose **Regular** or **Consolidated**.
4. Enter the report name, ESRS version, and reporting period.
5. Choose whether to start with no import, copy from another ESRS report, use Double Materiality, use Gap Analysis, or, where available, import CO2 data.
6. In the report, work through **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.
7. Use **More actions** for downloads, Step 1 export, and data import management where permissions allow.

## System Behavior

A regular ESRS report stores the selected ESRS version, reporting period, optional linked Double Materiality report, optional linked Gap Analysis report, optional copied source report, optional source entities, step statuses, page blockers, disclosure selections, data point definitions, entity-specific disclosures, and data collection workflow id.

For **ESRS Simplified (Draft)**, the UI shows a warning that the draft standard is subject to change and data migration to the final ESRS is not guaranteed. In the live test, a newly started Simplified Draft report showed the four disclosure groups at 100 percent after data collection started, because no ESRS assignees or entity-level recipients were attached.

## Data Model

Core records are the ESRS disclosure report, disclosure requirement array, data point definitions, data collection workflow, report pages, requests, comments, attachments, reporting entities, and source report references.

## States And Statuses

Reporting steps use **not started**, **in progress**, **locked**, and **completed**. Disclosure requirements use **in progress**, **completed**, and **not included**. The screen labels for the four reporting steps are **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.

## Validation And Error Handling

Report creation requires a name, ESRS version, and reporting period. Import choices require the related source report. Consolidated reports require at least two source ESRS reports. When excluding disclosure requirements or datapoints, the user may need to provide justifications depending on the exclusion reason.

## Imports, Exports, And Integrations

Supported report creation and management paths include Double Materiality import, Gap Analysis import, copy from existing ESRS report, consolidated reports from multiple ESRS source reports, CO2 data import for supported datapoints, data downloads, and Step 1 selection export.

## Notifications

Starting data collection can create workflow notifications and requests. Explicit request rows appear under **Requests** only when there are assigned contributors, collaborators, or entity recipients. Starting the live validation report without ESRS assignees did not create visible ESRS request rows.

## Edge Cases

Do not describe **Requests** as an ESRS-only area. It is global and can contain rows from EU Taxonomy, CO2, ESRS, and other modules. Do not describe entity managers as global module managers. Do not assume that a DMA or Gap Analysis import option appears for every ESRS version; the live Simplified Draft Gap Analysis creation did not show the optional DMA selector.

## Source Evidence

- [Importing CO2 Data into an ESRS Report](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000348866-importing-co2-data-into-an-esrs-report.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Reporting.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ReportingDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/CollectDataTab.tsx`
- `apps/frontend/src/components/Modals/NewEsrsReportingModal.tsx`
- `apps/frontend/src/components/Modals/ESRS/DisplayDataPointModal.tsx`
- `apps/frontend/src/components/Modals/ESRS/ExcludeDisclosureModal.tsx`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.controller.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.service.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.schema.ts`
- `libs/model/src/esrs/esrs-disclosure-reporting.ts`
- `apps/api/src/app/esrs/listeners/data-collection-worflow-status-update-listener.ts`

## Imported Freshdesk Content

### Importing CO2 Data into an ESRS Report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000348866-importing-co2-data-into-an-esrs-report](https://daato.freshdesk.com/en/support/solutions/articles/103000348866-importing-co2-data-into-an-esrs-report)

If your greenhouse gas emissions data is already available in the CO₂ module, you can import it directly into the ESRS questionnaire, without manual duplication.

There are two ways to do this:

**1. During report creation**
Select **“Import data”** and choose the relevant CO₂ report.
The import will automatically be set up for all relevant data points from the selected report.

![Image](../../99-source-freshdesk/assets/articles/103000348866/image-001.png)

**2. Manually in Step 2**
Alternatively, you can configure the import in Step 2 **“Set up data collection.”**

Select **“Import”** for the relevant data points and choose the CO₂ report you want to use.
You can apply this either to individual data points or to multiple data points at once.


### ![Image](../../99-source-freshdesk/assets/articles/103000348866/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000348866/image-003.png)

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
- More efficient reporting: faster and smoother ESRS process
