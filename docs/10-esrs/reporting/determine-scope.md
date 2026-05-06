---
title: "Determine Scope"
module: "ESRS"
flow: "Reporting"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000183984-esrs-report-step-1-determine-the-scope.md"
---

# Determine Scope

## Purpose

It explains Step 1, where users decide which disclosure requirements and datapoints are included.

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

- [ESRS report, step 1: determine the scope](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000183984-esrs-report-step-1-determine-the-scope.md)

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

### ESRS report, step 1: determine the scope

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000183984-esrs-report-step-1-determine-the-scope](https://daato.freshdesk.com/en/support/solutions/articles/103000183984-esrs-report-step-1-determine-the-scope)

Go to the "Reports" tab in your ESRS module in the left-hand menu. Create a new report or click on an already existing one.

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-001.jpeg)

Once you have opened the report, you can see all the disclosure requirements that are part of the ESRS reporting in Step 1, "Determine Scope." If you have previously conducted a double materiality analysis with Daato, certain disclosure requirements and data points will already be activated or deactivated. In the "Report on?" column, it will show for each disclosure requirement and data point whether it is included (green) or excluded (grey). Even if the scope has been automatically defined by the integrated materiality assessment, it is advisable to review all disclosure requirements again and make adjustments if necessary. For more information on how to integrate the double materiality analysis into the report and how the automatic selection based on the materiality analysis works, you can refer to [this](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000333856-include-your-double-materiality-assessment-and-gap-analysis.md) article.

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-002.png)

If you have not conducted a double materiality analysis with Daato, all disclosure requirements are enabled by default. However, you can manually deactivate or reactivate them at any time, depending on the results of your materiality analysis, which you may have conducted outside of Daato. You can easily adjust the selection by toggling the switch in the "Report on?" column. This gives you full control and allows you to modify the selection based on your own decisions and the results of the materiality analysis.

You can also make use of phase-in provisions and exclude certain disclosure requirements. If you do so, for example with disclosure requirement E1-9, a window will appear prompting you to provide reasons for temporarily excluding the requirement from your report or for including it despite the phase-in. Once you click “Confirm,” the disclosure requirement will be excluded or included as part of your ESRS reporting and will become inaccessible or accessible accordingly.

In addition, you have the option to exclude voluntary datapoints. You can manually deselect individually marked datapoints or exclude multiple datapoints at once by selecting several disclosure requirements and using the header of the standard to exclude all voluntary datapoints within that standard with a single click.

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-003.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-004.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-005.png)

If you want to provide additional disclosures beyond what is required, you can do so by clicking "Add Company-Specific Disclosure Requirements."

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-006.jpeg)

Once you have completed the list of disclosures to be included or excluded from your report, click on "Mark as Completed" and navigate to Step 2.

![Image](../../99-source-freshdesk/assets/articles/103000183984/image-007.png)


### **The data points differ from the EFRAG IG 3 list. Why?**

In some cases, the data points in the IG3 list can only be represented through multiple questions and are therefore depicted in the software by multiple data points. In other cases, the opposite is true, where data points from IG3, for example, are actually only part of another data point. The completeness of the data points in our software has been confirmed by the auditor Rödl & Partner and has also been reviewed once again by the auditor DDP against the latest EFRAG IG3 data point list as part of the PS880 audit, fully covering all the data points mentioned therein. Upon request, we will be happy to provide you with a document that contains a complete mapping of the IG3 data point IDs to our data points. Please contact us at support@daato.net for this.

**How are "Conditional" and "Alternative" Datapoints handled?**

Conditional data points in Daato are either explicitly named with the corresponding conditions from the ESRS or are controlled by preceding questions that influence the subsequent data points. For example: "Does XZ exist?" – If "No" is selected, no further associated data points will appear.

Alternative data points are represented in Daato through appropriate naming (e.g., "Amount of produced or used microplastics") or free-text fields that provide full flexibility in answering. Additional information regarding the entries can always be added through the comment function.


### **Why can da****ta points be marked as non-material if the disclosure requirement is material?**

The disclosure of information required under a disclosure requirement concerning key figures (including their individual data points) does not have to be reported if the information is not material (ESRS 1 para. 34). This applies to almost all data points. However, it is important that the essence of a disclosure requirement is maintained, even if various data points within it are marked as non-material, as long as the disclosure requirement itself is material.

> Video: [HeyGen video player](https://app.heygen.com/embeds/34d8523b8cd84bef8d911157bb880a14)

**The first revision of the ESRS standards has been published. When will the data points in the software be updated accordingly?**

The changes are currently in draft form. A public consultation will take place first, and only then can the European Commission adopt a final version. Additionally, an updated data point list from EFRAG is not yet available.

We want to avoid unnecessary extra work from premature adjustments, so we will wait to see which data points are ultimately adopted as binding.

Once the final data point list is published, we will update the software accordingly and inform you in a timely manner.

**Will my entity specific sustainability topics from the DMA be incorporated into my reporting when I create a new report?**

Entity specific sustainability matters created as part of the DMA are not automatically incorporated into the reporting. The topics created do not always require separate disclosure, and they are often related to existing standards. If an entity specific matter is not included in the required disclosures and you would like to provide additional information, you can manually create entity specific disclosures.
