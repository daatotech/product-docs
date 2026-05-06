---
title: "Gap Analysis Flow Overview"
module: "ESRS"
flow: "Gap Analysis"
status: code-and-live-partially-validated
source_count: 0
source_articles: []
---

# Gap Analysis Flow Overview

## Purpose

Gap Analysis helps users assess whether required ESRS datapoint information is available before or alongside ESRS reporting. It uses the same disclosure and datapoint structure as ESRS reporting, but focuses on scope and data availability rather than final report writing.

Live validation on 2026-05-06 created `ESRS Live Validation 2026-05-06 Gap Analysis` for year 2026 using **ESRS Simplified (Draft)**.

## User Roles And Permissions

ESRS module managers can create, update, delete, list, and view Gap Analysis reports. ESRS reporters can access Gap Analysis, view it, and update datapoints. Entity assignments still come from **Reporting structure**.

## Entry Points

Open **Modules** > **ESRS** > **Gap analysis** or use the ESRS side navigation item **Gap analysis**. The list screen shows existing Gap Analysis reports, reporting-period filters, ESRS version filters, and **New Gap analysis**.

## Main User Flow

1. Open **Gap analysis**.
2. Select **New Gap analysis**.
3. Enter a title.
4. Select the ESRS version.
5. Select the year of analysis.
6. Optionally link a Double Materiality report when the selected ESRS version supports it.
7. Open the report and work through **Determine scope** and **Setup data availability and collection**.

## System Behavior

Gap Analysis is stored through the ESRS disclosure-reporting backend with the `gapAnalysis` flag and a year. It has a shorter step flow than reporting: **Determine scope** and **Setup data availability and collection**. The live Simplified Draft Gap Analysis displayed the same draft-standard warning as ESRS reporting.

## Data Model

A Gap Analysis report stores name, year, ESRS version, optional Double Materiality report id, disclosure requirements, datapoint definitions, step status, page blockers, and availability/collection metadata.

## States And Statuses

The Gap Analysis list shows reports by year and ESRS version. Inside the report, **Determine scope** uses **Report on?** and **Do not report on** filters. The second step uses data availability and collection setup states.

## Validation And Error Handling

The create dialog requires a title, ESRS version, and year before **Create** is enabled. For the Simplified Draft version, the live creation dialog did not show the optional Double Materiality selector.

## Imports, Exports, And Integrations

Gap Analysis can be linked to Double Materiality where supported and can later be selected as import data when creating an ESRS reporting report.

## Notifications

Gap Analysis itself does not send global requests simply by being created. Notifications or request behavior depends on later collection setup and assignees.

## Edge Cases

Do not present Gap Analysis as legally required. It is a preparation and availability workflow. Do not assume all ESRS versions expose the same import options.

## Source Evidence

- No Freshdesk source article mapped yet.

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisReport.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisSelectList.tsx`
- `apps/frontend/src/components/Modals/NewGapAnalysisModal.tsx`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.controller.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.service.ts`
- `libs/model/src/esrs/esrs-gap-analysis-reporting.ts`
