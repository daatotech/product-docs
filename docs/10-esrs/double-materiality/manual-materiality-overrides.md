---
title: "Manual Materiality Overrides"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000323306-change-materiality-levels-of-iros-or-sustainability-matters.md"
---

# Manual Materiality Overrides

## Purpose

It explains manual materiality changes and justifications.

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

- [Change materiality levels of IROs or Sustainability Matters](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000323306-change-materiality-levels-of-iros-or-sustainability-matters.md)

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

### Change materiality levels of IROs or Sustainability Matters

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000323306-change-materiality-levels-of-iros-or-sustainability-matters](https://daato.freshdesk.com/en/support/solutions/articles/103000323306-change-materiality-levels-of-iros-or-sustainability-matters)

Daato also allows you to manually adjust the materiality levels of IROs and sustainability topics. This may be necessary, for example, if you have carried out a materiality analysis outside of Daato and want to import the results or map them to Daato.

**Manually change the materiality level of IROs:**

This works in step 3 of the materiality analysis. Here you can select the IRO using the box in front of it and then select "Edit rating manually" at the top of the table. This allows you to manually adjust the score. Click on the IRO to see the updated rating.

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-003.png)

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-004.png)

**Manually change the materiality level of sustainability topics:**

You can also manually change the materiality level of sustainability topics. To do this, click on the pencil icon and then adjust the materiality level.

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000323306/image-006.png)

**Frequently Asked Questions:Where can I track manual changes to the materiality level of sustainability topics?**All sustainability topics in the table have a history log where you can track changes.
