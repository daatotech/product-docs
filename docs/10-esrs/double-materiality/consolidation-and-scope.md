---
title: "Consolidation And Scope"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000309550-consolidation-determination-of-the-scope-of-the-assessment.md"
---

# Consolidation And Scope

## Purpose

It explains DMA scope in relation to reporting boundaries.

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

- [Consolidation / Determination of the scope of the assessment](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000309550-consolidation-determination-of-the-scope-of-the-assessment.md)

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

### Consolidation / Determination of the scope of the assessment

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000309550-consolidation-determination-of-the-scope-of-the-assessment](https://daato.freshdesk.com/en/support/solutions/articles/103000309550-consolidation-determination-of-the-scope-of-the-assessment)

At the beginning of a materiality analysis, each company must determine which group of (subsidiary) companies should be considered within the scope of the analysis. It is important to note that not all companies included in the scope of the materiality analysis necessarily have to be included later in the consolidation scope for the management report. In principle, only those companies for which significant impacts, risks, and opportunities (IROs) at the group level have been identified should be included in the consolidation scope of sustainability reporting.

Companies should therefore include subsidiaries in the scope of the materiality analysis where IROs in operations and/or in upstream or downstream value chains cannot be excluded from the outset.

The following **guiding questions** can be helpful at this stage:

- How was the consolidation scope of the financial reporting determined?
- Are there subsidiaries that were not previously considered because they were not financially significant?
- Could these subsidiaries have impacts on the environment or the company’s stakeholders?
- To what extent does the company know its upstream and downstream value chains?
- Where must I consider aspects outside my company's boundaries to get a complete picture of the IROs?
- What are the key characteristics of my upstream and downstream value chains? (Who are the stakeholders, and which natural, human, or social resources play a role?)
- Has the company implemented sustainability-related due diligence processes?
- Are there processes within the company to ensure that (potential) negative impacts are identified and prevented or mitigated?


### **How does it work on Daato?**

On Daato, you have various options to incorporate your subsidiaries into the materiality analysis.

On one hand, you can designate the employees of these subsidiaries as stakeholders and include them in the materiality analysis as such. You can read how this works here.

On the other hand, in the evaluation of each IRO, you can specify whether it represents a direct impact of the entire company, actors in the value chain, or one or more subsidiaries. You can document this as follows:

![Image](../../99-source-freshdesk/assets/articles/103000309550/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000309550/image-002.png)
