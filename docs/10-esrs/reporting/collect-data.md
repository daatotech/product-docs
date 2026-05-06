---
title: "Collect Data"
module: "ESRS"
flow: "Reporting"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000183988-esrs-report-step-3-collect-data-for-all-data-points.md"
---

# Collect Data

## Purpose

It explains Step 3, where users enter data, collect assigned input, and monitor completion.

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

- [ESRS report, step 3: collect data for all data points](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000183988-esrs-report-step-3-collect-data-for-all-data-points.md)

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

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

### ESRS report, step 3: collect data for all data points

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000183988-esrs-report-step-3-collect-data-for-all-data-points](https://daato.freshdesk.com/en/support/solutions/articles/103000183988-esrs-report-step-3-collect-data-for-all-data-points)

Once you have completed the preparatory process in Step 2 and set everything up, you can begin the data collection by setting a **due date** and drafting a **message** to all recipients. You can then launch the data collection, and requests (via email notifications) will be sent directly to all individuals assigned to the respective entities from which you wish to collect data. These individuals will respond to the requests, and you will receive a notification once the feedback has been submitted.

![Image](../../99-source-freshdesk/assets/articles/103000183988/image-001.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000183988/image-002.png)

**Can I still make changes to the assignments after starting data collection?**

Yes, but all ongoing queries will be stopped if step 2 is reopened. Therefore, it is important to carefully consider in this step who should be assigned and involved.

**My data providers are unable to submit the data. Why?**

Data providers must complete the data points before the response can be sent.

**What happens after the due date of my data collection has passed?**

Once the deadline has passed, the status will simply change to *"Pending (Overdue)"*. However, it is still possible to edit both the requests and the data collection.

**When are data provider answers reflected in a data point?**

In **aggregated data collections**, quantitative answers are automatically summed across all entities, and qualitative answers can be copied into the final answer field using the copy button.

In **manual data collection**, quantitative responses must be entered manually by the responsible person. Qualitative responses can be copied. The "Copy all inputs" button copies all responses and indicates which data provider submitted each response.

**What happens if I delete an entity in a running data collection?**

If user deletes an entity from the organizational structure, that entity and all the data that it has ever provided to any report will be deleted as well.

**Why do the data points shown in Step 1 and 2 differ from those in Step 3?**

In Step 1 and 2, all potential data points are displayed so users can define scope and set up data collection. In Step 3, only the relevant data points appear. Some are hidden because they depend on answers given to previous questions (for example, a “Yes” answer might trigger follow-up data points). This logic keeps Step 3 focused and easier to navigate.
