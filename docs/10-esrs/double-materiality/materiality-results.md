---
title: "Materiality Results"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000269160-understand-your-double-materiality-assessment-results.md"
---

# Materiality Results

## Purpose

It explains the assessment results output.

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

- [Understand your Double Materiality Assessment results](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269160-understand-your-double-materiality-assessment-results.md)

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

### Understand your Double Materiality Assessment results

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000269160-understand-your-double-materiality-assessment-results](https://daato.freshdesk.com/en/support/solutions/articles/103000269160-understand-your-double-materiality-assessment-results)

Once you are done assessing all the sustainability matters, it's result time!

> Video: [HeyGen video player](https://app.heygen.com/embeds/5e6af74431764d8e9057b1df80e28e0b)


We built 4 different views for you to understand your materiality results:

- The table view - it displays the table similarly as during the assessment but this time aggregate the different results for each type of assessment.
- The matrix view - it displays the same content as the table view but in a different format, where you can quickly locate the most material matters of your organization
- The ranking view ( the most useful view!) - it aggregates and directly displays the impacts, risks and opportunities assessment for each sustainability matter, in the right order.
- The IRO view - it displays the same content as the ranking view, butmakes it easier if you are trying to find specifiy impacts, risks or opportunities (IROs).

![Image](../../99-source-freshdesk/assets/articles/103000269160/image-001.png)

To learn more about our scoring model, click here: [https://daato.freshdesk.com/en/support/solutions/articles/103000280751-double-materiality-assessment-on-daato-overview](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md)

![Image](../../99-source-freshdesk/assets/articles/103000269160/image-002.png)

**Are IRO evaluation results rounded down or up when aggregating different ratings?**

No, actually the value is rounded down, so 4.5 becomes 4.
