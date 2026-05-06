---
title: "Definitions"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000307693-set-common-definitions-for-key-terms.md"
---

# Definitions

## Purpose

It explains common DMA definitions configured in ESRS settings.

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

- [Set common definitions for key terms](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000307693-set-common-definitions-for-key-terms.md)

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

### Set common definitions for key terms

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000307693-set-common-definitions-for-key-terms](https://daato.freshdesk.com/en/support/solutions/articles/103000307693-set-common-definitions-for-key-terms)

If you want to involve colleagues or other stakeholders in the assessment of impacts, risks and opportunities (IROs), it is important that they base their assessment on the same assumptions.

For example, in the case of environmental risks, you and the stakeholders involved need to assess what the resulting level of expected financial effects is. Here it is important that you specify certain threshold values at group level for all stakeholders involved in order to obtain meaningful answers.

You can do this in the Settings menu item via the “Double materiality definitions” tile:

![Image](../../99-source-freshdesk/assets/articles/103000307693/image-001.png)

You will now see the various core terms of the assessment scheme for the dual materiality analysis and can add key questions / comments to the terms mentioned here and also describe or define the various assessment criteria in more detail:

![Image](../../99-source-freshdesk/assets/articles/103000307693/image-002.png)

Stakeholders who are now invited by you to evaluate the IROs will then see the definitions you have added under the terms.

**Risk assessments and relationship to risk management**

When assessing risks using the two questions on the probability of occurrence and the amount of the expected financial impact, it is important that you are guided by the company's established internal risk management practices and apply the same threshold values or assessment schemes using the definitions.

**Frequently Asked QuestionsHow do my stakeholders see the definitions?**
The definitions are displayed directly below the scale values in the IRO assessment.
