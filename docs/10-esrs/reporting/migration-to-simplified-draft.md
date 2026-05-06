---
title: "Migration To Simplified Draft"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000398859-copy-data-from-an-existing-esrs-delegated-act-2023-report-to-the-esrs-simplified-draft.md"
---

# Migration To Simplified Draft

## Purpose

It explains the Simplified Draft copy/migration behavior visible in report creation and warning messages.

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

- [Copy data from an existing ESRS Delegated Act 2023 report to the ESRS Simplified Draft](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000398859-copy-data-from-an-existing-esrs-delegated-act-2023-report-to-the-esrs-simplified-draft.md)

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

### Copy data from an existing ESRS Delegated Act 2023 report to the ESRS Simplified Draft

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000398859-copy-data-from-an-existing-esrs-delegated-act-2023-report-to-the-esrs-simplified-draft](https://daato.freshdesk.com/en/support/solutions/articles/103000398859-copy-data-from-an-existing-esrs-delegated-act-2023-report-to-the-esrs-simplified-draft)

When creating a new ESRS report based on the Simplified ESRS Draft, you can reuse data from an existing ESRS report created under the Delegated Act 2023.

This feature helps you transfer already collected data into the new structure and reduces manual effort when getting familiar with the updated draft standard.


## How it works

When creating a new ESRS report based on the Simplified ESRS Draft:

- You will have the option to copy data from an existing ESRS report (Delegated Act 2023)
- Once selected, compatible data from the existing report will be transferred into the new report format

This allows you to continue working with previously collected data in the context of the new draft structure.


## ![Image](../../99-source-freshdesk/assets/articles/103000398859/image-001.png)


## What gets copied

The system will only transfer data where a **direct match between old and new data points exists**.

A direct match refers to a data point that exists in the new Simplified ESRS Draft **with the same content, structure, and format** as in the source report.


## What does not get copied

Due to structural differences between the Delegated Act and the Simplified ESRS Draft, not all data can be transferred.

The following limitations apply:

- Data points that **do not exist anymore** in the new draft
- Data points that have been **merged, restructured, or changed in format**
- Newly introduced data points in the Simplified ESRS Draft
- Any content that cannot be mapped one-to-one

These elements must be reviewed, updated, or newly created in the new report.


## Important notes


### Draft status of the Simplified ESRS

The Simplified ESRS Draft is currently **not yet adopted by the European Commission** and remains subject to change.

This means:

- Structures and data points may still change
- Already transferred data may need to be revised later
- We cannot guarantee full compatibility with future final versions


### Data transfer limitations

The copy function is designed to **support your workflow - not to produce a final report**.

Please note:

- Only **identical data points** are transferred
- Differences in structure or format may require **manual re-entry**
- Some data may be **partially transferred or lost**


### Review is required

All transferred data should be carefully reviewed:

- Validate all data points for completeness and correctness
- Update or complement missing information
- Ensure alignment with the new structure and requirements

This also applies to narrative report content (e.g. disclosures), which is only carried over if the corresponding requirement still exists.
