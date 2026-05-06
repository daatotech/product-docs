---
title: "Include DMA And Gap Analysis"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000333856-include-your-double-materiality-assessment-and-gap-analysis.md"
---

# Include DMA And Gap Analysis

## Purpose

This page explains when a Double Materiality Assessment or Gap Analysis can be used as source data for an ESRS reporting workflow.

Live validation on 2026-05-06 confirmed that the **New report** modal offers import choices including **None**, **Copy data from report**, **Double Materiality**, and **Gap analysis**. It also confirmed the current Simplified Draft behavior: the UI shows a draft-standard warning, and Simplified Draft source choices are version-dependent.

## User Roles And Permissions

Admin and ESRS module manager users can create reports and choose source data. ESRS reporters can work in reporting where assigned. Entity managers and entity approvers affect entity-level collection and review after the reporting setup exists; they do not choose source reports by virtue of their entity assignment alone.

## Entry Points

Open **Modules** > **ESRS** > **Reporting** and select **New report**. Source choices appear in the report creation modal. Existing report data import can also be managed later from **More actions** > **Manage data import** where the user's permissions allow.

## Main User Flow

1. Open **Reporting** and select **New report**.
2. Choose **Regular**.
3. Enter the report name, ESRS version, and reporting period.
4. In the import section, choose **Double Materiality** or **Gap analysis**.
5. Select the available source report for the same compatible ESRS version.
6. Create the ESRS report.
7. Review imported scope and setup in **Determine scope** and **Setup data collection** before starting collection.

## System Behavior

When a DMA is imported, the reporting workflow uses the material sustainability matters to influence the report scope. When a Gap Analysis is imported, the reporting workflow can reuse the disclosure scope and data collection setup prepared in the Gap Analysis.

The code stores source links as `doubleMaterialityReportId` and `gapAnalysisReportId` on the ESRS disclosure report. The report also stores the ESRS version, reporting period, disclosure selections, datapoint definitions, entity-specific disclosures, workflow status, and data collection workflow id.

For **ESRS Simplified (Draft)**, the UI warns that the standard is still a draft and that migration to the final ESRS is not guaranteed. The live Gap Analysis creation modal did not show an optional DMA selector for Simplified Draft, which matches the code path that hides that selector for the `esrs_simplified` version.

## Data Model

Core records are the ESRS disclosure report, source Double Materiality report, source Gap Analysis report, disclosure requirements, datapoint definitions, data collection setup, reporting entities, and source report references.

## States And Statuses

Reporting steps use **not started**, **in progress**, **locked**, and **completed**. Disclosure requirements use **in progress**, **completed**, and **not included**. The screen labels for the four reporting steps are **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.

## Validation And Error Handling

Report creation requires a name, ESRS version, and reporting period. Import choices require the related source report. Consolidated reports require at least two source ESRS reports. When excluding disclosure requirements or datapoints, the user may need to provide justifications depending on the exclusion reason.

## Imports, Exports, And Integrations

Supported source paths include Double Materiality import, Gap Analysis import, copying an existing ESRS report, consolidated reports from multiple ESRS source reports, and CO2 data import for supported datapoints. The Freshdesk source notes that cross-version imports are not supported because the disclosure structures can differ; the current code contains explicit compatibility handling for Delegated Act 2023 and Simplified Draft copy behavior, so user-facing docs should describe what the current UI offers rather than promise broad cross-version compatibility.

## Notifications

Importing DMA or Gap Analysis data does not by itself notify request recipients. Notifications and request rows are created later when data collection is started and assigned recipients exist.

## Edge Cases

Do not imply that IROs are automatically linked into every reporting datapoint. The imported Freshdesk article is explicit that DMA import focuses on material sustainability matters; IRO references can be added manually through documents or comments.

Do not assume that every source selector appears for every ESRS version. In the live Simplified Draft Gap Analysis flow, the optional DMA selector was not visible.

## Source Evidence

- [Include Your Double Materiality Assessment and Gap Analysis](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000333856-include-your-double-materiality-assessment-and-gap-analysis.md)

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

### Include Your Double Materiality Assessment and Gap Analysis

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000333856-include-your-double-materiality-assessment-and-gap-analysis](https://daato.freshdesk.com/en/support/solutions/articles/103000333856-include-your-double-materiality-assessment-and-gap-analysis)

If you have conducted your Double Materiality Assessment and/or a Gap Analysis with Daato or uploaded your results to Daato, you can directly integrate them into your reporting process. Your data will then be automatically transferred into the reporting workflow.

**Integrating the Double Materiality Assessment**

The identified material sustainability matters are automatically linked to the corresponding ESRS disclosure requirements and data points. This simplifies the identification of relevant data points and reduces manual effort. You can easily select your finalized materiality report when creating a new report under “Double Materiality (optional).”

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-001.png)

By linking your material sustainability matters with ESRS data points known as "Mapping", you receive a clear and automated selection of the relevant disclosure requirements and data points in Step 1 of the reporting process. [This article](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000339970-mapping-of-sustainability-topics-to-esrs-data-points.md) explains the structure of this mapping and the underlying process.


```
Note: Double Materiality Assessments and Gap Analyses can only be used within the same ESRS version. Cross-version imports (e.g. Delegated Act 2023 to Simplified Draft) are not supported due to structural differences.
```

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-003.png)

**Integrating the Gap Analysis**

When you integrate your gap analysis into the ESRS reporting, the scope defined by you in Step 1 is automatically carried over. The selection of datapoints, along with all provided justifications, is mirrored accordingly in Step 1 of the reporting process.
Additionally, the data collection setup from Step 2, including assigned colleagues, selected collection methods, and detailed datapoint information, is automatically transferred into the reporting.

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-004.png)

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000333856/image-006.png)

**Can I update my Double Materiality Assessment or Gap Analysis after making changes?**

Yes, this is possible. You can update imported data at any time or integrate a DMA or gap analysis into a report afterwards. In doing so, your current report data will be overwritten by the imported data. Since this action cannot be undone, you will be asked to confirm the import beforehand,  ensuring that no data is accidentally replaced.

**How can IROs created in the DMA be linked to reporting or individual data points?**

Currently, importing the DMA into a report focuses on the material sustainability matters, in order to understand the scope of the reporting. There is no automatic way to link IROs with the reporting.

To reference IROs:

- Use the upload function to attach a document naming the related IRO.
- Add a comment to a data point referencing the IRO. You can also insert a link to the IRO assessment from the DMA directly in the comments (Note: The link must be copied and pasted into the browser to access).
