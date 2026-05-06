---
title: "Copy Assessment"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000392748-copying-a-double-materiality-assessment-report.md"
---

# Copy Assessment

## Purpose

It explains copying DMA reports as a starting point.

## User Roles And Permissions

ESRS module managers can create and manage DMA reports. Access to the DMA area is controlled by ESRS module permissions. Stakeholder survey recipients can provide input through survey/request flows without becoming ESRS module managers.

## Entry Points

Open **Modules** > **ESRS** > **Double Materiality**, or use the ESRS side navigation item **Double Materiality**. The Double Materiality screen has **Reports** and **Stakeholder management** tabs.

## Main User Flow

1. Add stakeholders in **Stakeholder management** when surveys are needed.
2. Create or import a Double Materiality report.
3. Work through **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**.
4. Use **Send Survey** from the scoping step when stakeholder input is needed.
5. Review results and use the DMA outcome later when creating or updating an ESRS report.

## System Behavior

A DMA report stores its ESRS version, start and end dates, assessment reports, report steps, documentation uploads, and materiality lock state. The implementation supports custom sustainability matters, custom IROs, IRO import, stakeholder groups, survey requests, manual assessments, and result exports.

## Data Model

Important records are the DMA report, assessment report rows, ESG issue groups, IROs, stakeholder groups, stakeholders, surveys, survey requests, activities, and uploaded documentation.

## States And Statuses

DMA report steps use **not started**, **in progress**, and **complete**. The step identifiers in code are `scope`, `indentifyIROs`, `assetIROs`, and `report`; the user-facing labels are **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**.

## Validation And Error Handling

DMA creation requires a report name and date range. Import requires assessment report data and may include IRO data. The backend rejects duplicate report names and invalid import data.

## Imports, Exports, And Integrations

DMA can be created from scratch, copied from a base report, imported with assessment/IRO data, exported, and used as source input for ESRS reporting or Gap Analysis where the selected ESRS version supports it.

## Notifications

Stakeholder surveys and IRO collaboration can notify selected recipients. These are distinct from ESRS reporting data requests.

## Edge Cases

Do not describe stakeholder surveys as the same thing as global **Requests**. They are related but have their own DMA survey model. The implementation step names contain historical spelling typos, but documentation should use the visible labels.

## Source Evidence

- [Copying a Double Materiality Assessment Report](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000392748-copying-a-double-materiality-assessment-report.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/MaterialityDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ManageSustainabilityMatters.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/StakeHolderManagement.tsx`
- `apps/api/src/app/esrs/double-materiality/double-materiality.controller.ts`
- `apps/api/src/app/esrs/double-materiality/double-materiality.service.ts`
- `apps/api/src/app/esrs/double-materiality/double-materiality.schema.ts`
- `libs/model/src/esrs/double-materiality-report.ts`
- `libs/model/src/workflows/doubleMateriality.ts`

## Imported Freshdesk Content

### Copying a Double Materiality Assessment Report

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000392748-copying-a-double-materiality-assessment-report](https://daato.freshdesk.com/en/support/solutions/articles/103000392748-copying-a-double-materiality-assessment-report)

If you want to use an existing Double Materiality Assessment (DMA) report as a basis for a new report, you can copy it when creating a new report.


## **When is this feature useful?**

Copying a report is especially helpful in the following situations:

- **Reviewing existing reports:** Revisit a previously completed report and make targeted adjustments.
- **Rolling reports forward to a new reporting year:** Use a report from the previous year as a starting point for the next reporting period.
- **Saving time on similar assessments:** If sustainability topics, IROs, and evaluations remain largely consistent, a previous report can serve as a solid baseline.
- **Maintaining consistency across reporting periods:** Using an existing report helps ensure continuity and traceability in your double materiality assessment over time.


## **How to copy a Double Materiality Assessment report**

1. Go to the overview of your Double Materiality Assessment reports in the ESRS module.
2. Click "New report".
3. Select "Create empty report".
4. Enter the details for the new report (Report name and Reporting period)
5. Use the field Copy DMA report.
6. Select the existing report you want to use as a template from the list.
7. Click "Create".

![Image](../../99-source-freshdesk/assets/articles/103000392748/image-001.png)

After creating the report, a new Double Materiality Assessment report will be generated based on the selected source report.


## **What content is copied?**

When copying a report, data from all relevant steps of the Double Materiality Assessment is transferred, including:

- Selected sustainability matters
- IRO list
- IRO evaluations
- Materiality assessment

This provides a solid starting point that you can review and adapt to the new reporting period.

**Note:** Surveys are not copied when duplicating a DMA report. Surveys are linked to a specific data collection process and reporting period and therefore need to be created again if required for the new report.


## **Audit trail in the copied report**

Within the report workflow, it is visible that the report was created as a copy of an existing report. You can view this information in thehistory. To access it, open the **three dots menu** of the selected item and select **History**. The original report is linked in the copied report, allowing you to directly navigate to it.

This helps with:

- Comparing the new report with the original report
- Tracking changes over time
- Using previous reports as a documented baseline

![Image](../../99-source-freshdesk/assets/articles/103000392748/image-002.png)

**Note:**The copy function is intended to provide a working basis for a new report. After copying, review all transferred content carefully and adjust it where necessary to reflect the new reporting period, updated circumstances, or new insights.
