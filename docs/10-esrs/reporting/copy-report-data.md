---
title: "Copy Report Data"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000396606-copy-data-from-an-existing-esrs-report.md"
---

# Copy Report Data

## Purpose

It explains the report creation option for copying data from an existing ESRS report.

Live validation on 2026-05-06 created a report named `ESRS Live Validation 2026-05-06 Report`. The report used **ESRS Simplified (Draft)**, showed a draft-standard warning, moved through **Determine scope**, **Setup data collection**, and **Collect & enter data**, and exposed **More actions** with **Download data**, **Export Step 1 selections**, and **Manage data import**.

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

- [Copy data from an existing ESRS report](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000396606-copy-data-from-an-existing-esrs-report.md)

Validation evidence: Partially live-validated on 2026-05-06 in `https://hop-ass.daato.io`: the related screen, modal, or navigation was checked, but the full downstream user flow was not completed end to end because it requires additional assigned users, source reports, or data volume.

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

### Copy data from an existing ESRS report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000396606-copy-data-from-an-existing-esrs-report](https://daato.freshdesk.com/en/support/solutions/articles/103000396606-copy-data-from-an-existing-esrs-report)

When creating a new ESRS report, you can save time by copying data from an existing report.


### **How it works**

When you create a new **standard (non-consolidated) ESRS report**, you will see a **“Copy data from report”** dropdown in the creation modal.

From there, you can:

- Select an existing ESRS report to copy from
- Remove the selection at any time before creating the report

If you choose a report, key configurations and data will be automatically transferred to your new report.


### **What gets copied**

If you select a report, the following information will be copied into your new report:

- **Scope selection**- Selected disclosure requirements (DRs) and data points (DPs)
  - Justifications for excluded DRs/DPs
- **Data point setup**- Data point descriptions
  - Data collection methods
  - Entity-specific disclosures
- **Collected data**- Values from previous data collection (both manual and entity data)
- **Report content**- Final disclosures
  - Assessment content and audit documentation


### **What does *not* get copied**

Some elements are intentionally not carried over to ensure proper data collection:

- Collaboration responses for manually collected data points
- Requests for collaborators or entity data collection
- Data collection progress (the process is not started automatically)


### **Important notes**

- All copied data is **pre-filled**, but **data collection must still be completed** in the new report.
- All data points are reset to **not completed**.
- The report always starts in **Step 1**, and later steps are locked until you proceed.


### **Tracking copied data**

For transparency, the system records that data was copied:

- Each copied element includes a **history entry**
- These entries reference the **original report** as the source
