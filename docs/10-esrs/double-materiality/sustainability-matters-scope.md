---
title: "Sustainability Matters Scope"
module: "ESRS"
flow: "Double Materiality"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000295588-select-your-relevant-sustainability-matters-to-define-your-dma-scope.md"
---

# Sustainability Matters Scope

## Purpose

It explains the first DMA step: selecting relevant sustainability matters.

Live validation on 2026-05-06 created `ESRS Live Validation 2026-05-06 DMA` using **ESRS Simplified (Draft)** and opened the report dashboard. The visible steps were **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**. The first step displayed **Environmental**, **Social**, and **Governance** groups plus **Send Survey** and additional documentation upload controls.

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

- [Select your relevant sustainability matters to define your DMA Scope](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295588-select-your-relevant-sustainability-matters-to-define-your-dma-scope.md)

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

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

### Select your relevant sustainability matters to define your DMA Scope

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000295588-select-your-relevant-sustainability-matters-to-define-your-dma-scope](https://daato.freshdesk.com/en/support/solutions/articles/103000295588-select-your-relevant-sustainability-matters-to-define-your-dma-scope)

The first task in the double materiality assessment is to identify relevant sustainability topics that serve as the basis for the assessment of impacts, risks and opportunities.

> Video: [HeyGen video player](https://app.heygen.com/embeds/45f2a1280e994236afc4fc63f028989d)


> Video: [HeyGen video player](https://app.heygen.com/embeds/db92edc4ee6f4d5cbd1f47f8a1271776)

> Video: [HeyGen video player](https://app.heygen.com/embeds/ceb0d4a2ae744983b01843b22f633e21)


> Video: [HeyGen video player](https://app.heygen.com/embeds/5d1035c002c54818bf9d159df3bf07ba)


```
For this purpose, EFRAG provides a list of various sustainability topics in ESRS 1 AR 16, which are considered the “long list” of sustainability topics. This list should now - if necessary - be supplemented with company-specific sustainability topics, but also reduced by excluding non-relevant sustainability topics - and thus becomes the so-called “medium list”.
```

![Image](../../99-source-freshdesk/assets/articles/103000295588/image-001.png)

You have the option of either carrying out this step yourself or using surveys to involve internal and external stakeholders via the software to help you with the task.

**Define relevant sustainability topics on your own**

Access the list of these sustainability matters by clicking on their relevant ESG category, “Environment”, “Social” or “Governance”.


![Image](../../99-source-freshdesk/assets/articles/103000295588/image-002.png)

These categories are broken down into several folders, that are directly linked with each ESRS standard. For each sustainability matter, you can mark them as irrelevant to your company by turning off its toggle. Bear in mind that a justification is required every time a matter is excluded from your report, for audit purposes.

![Image](../../99-source-freshdesk/assets/articles/103000295588/image-003.png)

**Defining relevant sustainability topics with stakeholders**

When defining relevant sustainability topics, you can also involve all stakeholders that you have previously created at Daato and ask them to define the relevance of the individual sustainability aspects, from “very low” to “very high”. Stakeholders then also have the opportunity to suggest additional company-specific topics. How this works is explained [here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment.md).

![Image](../../99-source-freshdesk/assets/articles/103000295588/image-004.png)

![Image](../../99-source-freshdesk/assets/articles/103000295588/image-005.png)


```
Bear in mind that each stakeholder will only be asked what topics should be included among their relevant category (i.e. Human resources for own workforce topics). This relevance is specified within the stakeholders’ group.
```

Based on the results of the stakeholder survey, you can then decide whether you want to include proposed company-specific sustainability topics or exclude sustainability topics that are not considered relevant.

Once you have finished creating your “medium list” of sustainability topics, you can mark the first step as complete and proceed with adding impacts, risks and opportunities to each selected sustainability topic.

**Upload of documents for environmental analysis**

If you have carried out an environmental analysis as part of your materiality analysis, you can also upload this.
