---
title: "ESRS Overview"
module: "ESRS"
flow: ""
status: code-and-live-partially-validated
source_count: 0
source_articles: []
---

# ESRS Overview

## Purpose

The ESRS module supports CSRD/ESRS preparation in EQS Sustainability Cockpit. It brings together Double Materiality Assessment, Gap Analysis, ESRS reporting, data collection, disclosure writing, analytics, and ESRS settings in one module area.

The live product currently exposes the ESRS side navigation with **Launchpad**, **Double Materiality**, **Gap analysis**, **Reporting**, **Analytics**, and **Settings**. The module card on **Modules** can still display **Module unavailable** even when direct ESRS screens are accessible to the logged-in admin user; document navigation should therefore use the visible menu labels and not assume the module card is the only entry point.

## User Roles And Permissions

Access is controlled by module roles, platform roles, and reporting-structure assignments. Admin and ESRS module manager users can create and manage ESRS reports, DMA reports, gap analyses, reporting-structure assignments, and module-specific user roles. ESRS reporters can access reporting and gap-analysis data entry surfaces. ESRS entity managers and entity approvers are assigned through **Reporting structure** and affect entity-level work, not global user management.

Data providers are request recipients. They are not the same as ESRS module managers or entity managers.

## Entry Points

Users enter the area from **Modules** > **ESRS** when available, or from ESRS sub-navigation after opening an ESRS screen. Supporting entry points are **Reporting structure**, **Users**, and **Requests** in the main navigation.

Within ESRS, the visible module navigation is: **Launchpad**, **Double Materiality**, **Gap analysis**, **Reporting**, **Analytics**, and **Settings**.

## Main User Flow

1. Set up users and reporting entities where entity-level collection is needed.
2. Optionally run a Double Materiality Assessment to decide material sustainability matters.
3. Optionally run a Gap Analysis to assess data availability and collection setup.
4. Create an ESRS report in **Reporting**.
5. Choose the ESRS version, reporting period, report type, and optional source data.
6. Work through the reporting steps: **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.
7. Use **Requests** to monitor explicit collaboration or data requests when the report setup creates them.

## System Behavior

The ESRS module uses shared report, request, reporting-structure, and data-collection services. A reporting report stores its own disclosure selection, data point definitions, step status, page blockers, linked DMA or Gap Analysis report, optional copied source report, optional CO2 import, ESRS version, and optional consolidation sources.

A live report created on 2026-05-06 defaulted to **ESRS Simplified (Draft)** and displayed a warning that the standard is a draft, subject to change, and may need later adjustment.

## Data Model

Important user-facing data objects are ESRS reports, DMA reports, gap-analysis reports, disclosure requirements, data points, data point definitions, reporting entities, data providers, requests, and data collection workflows.

The same ESRS disclosure-reporting model is used for standard ESRS reports and Gap Analysis reports. Gap Analysis is distinguished by a `gapAnalysis` flag and a year instead of a reporting period.

## States And Statuses

Reporting steps use **not started**, **in progress**, **locked**, and **completed** states. Disclosure requirements can be **in progress**, **completed**, or **not included**. Requests can appear as **Pending**, **Completed**, or other shared request states depending on the request lifecycle.

## Validation And Error Handling

Creation forms require a name and the relevant period or year. Report creation requires an ESRS version. Import options require a matching source report. Consolidated ESRS reports require at least two source reports in the backend validation.

## Imports, Exports, And Integrations

ESRS reporting can import from Double Materiality, Gap Analysis, copied ESRS reports, and in specific data-point cases CO2 reports. The reporting screen exposes **More actions** with **Download data**, **Export Step 1 selections**, and **Manage data import** where permissions allow.

## Notifications

Starting data collection can send data collection workflow notifications and create explicit requests only when recipients or collaborators are assigned. In the 2026-05-06 live validation, starting collection without ESRS assignees did not add ESRS rows to **Requests**.

## Edge Cases

The Simplified Draft version changes available options. In the live UI, Gap Analysis did not show the optional Double Materiality selector for the Simplified Draft version. Some module cards may show **Module unavailable** while direct ESRS screens remain accessible for admin validation.

## Source Evidence

- No Freshdesk source article mapped yet.

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Reporting.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ReportingDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/CollectDataTab.tsx`
- `apps/frontend/src/components/Modals/NewEsrsReportingModal.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/MaterialityDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ManageSustainabilityMatters.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisReport.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisSelectList.tsx`
- `libs/helpers/src/lib/permissions.ts`
- `apps/frontend/src/components/RoleAssignment.tsx`
