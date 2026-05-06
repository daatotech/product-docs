---
title: "Consolidate Reports"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000377813-consolidating-esrs-reports.md"
---

# Consolidate Reports

## Purpose

It explains the consolidated report creation option.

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

- [Consolidating ESRS Reports](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000377813-consolidating-esrs-reports.md)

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

### Consolidating ESRS Reports

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000377813-consolidating-esrs-reports](https://daato.freshdesk.com/en/support/solutions/articles/103000377813-consolidating-esrs-reports)

The consolidation feature streamlines the process of creating comprehensive, consolidated reports by bringing together multiple source reports into a single, unified document. It leverages automation and intelligent summaries to save time and improve accuracy.

The consolidated report is structured in three steps: defining the scope, summarizing the data, and writing the report. Unlike a regular report, data collection is omitted here, and only existing values from the source reports are used. While in a regular report, steps 2 and 3 involve setting up and performing data collection, in the consolidated report, these steps are combined into a single step, "**Summarize Data**".

Therefore, it is not possible to start new data collection. Instead, existing data from the selected reports is imported and merged.

Ensure that your **source reports are fully completed**. This means that all datapoints are completed, all data has been collected, all report sections are finalized and steps are finished. Only then is it recommended to begin the consolidation process.


```
Note: Only users with the roles of Admin and ESRS Module Manager can create and manage consolidated reports.
```

**Creating a New Report**

Click on "New Report" and select "Consolidated" as the report type. Enter the report details such as name and reporting period, then select the reports to be consolidated, and create the report.

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-002.png)

**Opening the Report**

After creation, you are directly taken to step 2. Step 1, which defines the scope of reporting, is already completed and is based on the reporting framework of the included reports. If you would like to review or adjust the scope, you can reopen this step at any time.

**Step 1: Determine Scope**

In this step, you define which disclosure requirements and data points should be part of the consolidated report. By default, all data points included in at least one of the included reports are also enabled in the consolidated report scope.

Data points that should not be part of the consolidated report can be excluded. However, it is not possible to add new data points that were not included in any of the source reports, as no data collection exists for them.

The menu allows you to view the original report entries, including the reasons for excluding individual disclosure requirements or data points, as well as an overview of which source reports they were included in or excluded from.

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-003.png)

**Step 2: Summarize Data**

The goal of this step is to merge the existing values and content from the source reports.

To do this, click on "Summarize Data" at the data point level. The values from the original report entries will appear below the respective data point.

- For **aggregated, quantitative values**, the values are automatically calculated for the consolidated report.

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-004.png)

- For **qualitative information** such as text fields, the original report entries can be automatically summarized by the AI by clicking on "Generate automatically".

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-006.png)

The menu of a data point also allows you to initiate collaboration if support is needed in merging the data and other colleagues should be involved. The menu also shows how the data was aggregated in the source report, as well as further details such as history, comments, and attachments.

**Step 3: Write Report**

In this step, the final report paragraph is written. The original report paragraphs from the source reports are displayed below the text field. Here, too, the report text can be summarized by the AI with a click on "Generate automatically". The completed report sections can then be finalized by clicking on "Mark as completed".

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-007.png)

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-008.png)

![Image](../../99-source-freshdesk/assets/articles/103000377813/image-009.png)

**Why are my original report input not displayed?**

Report entries are only displayed if the corresponding data point in the source report has been fully completed. Therefore, it's best to ensure that all data points and steps are fully completed before consolidation.
