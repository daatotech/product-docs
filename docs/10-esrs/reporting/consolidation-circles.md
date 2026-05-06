---
title: "Consolidation Circles"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000317050-esrs-report-step-2-2-different-consolidation-circles.md"
---

# Consolidation Circles

## Purpose

It explains how entity scope and aggregation relate to data collection.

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

- [ESRS report, step 2 (2): Different consolidation circles](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000317050-esrs-report-step-2-2-different-consolidation-circles.md)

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

### ESRS report, step 2 (2): Different consolidation circles

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000317050-esrs-report-step-2-2-different-consolidation-circles](https://daato.freshdesk.com/en/support/solutions/articles/103000317050-esrs-report-step-2-2-different-consolidation-circles)

A crucial feature in setting up your ESRS data collection is to make use of different consolidation circles. What does this mean?

> Video: [HeyGen video player](https://app.heygen.com/embeds/c3e18701ce504611881f4ab1f5266bbe)

In practice, it means you can send different data points to different groups with one click after having set up the data collection.

An example:

Within the ESRS, a company needs to provide data for a lot of environmental KPIs on the one hand, and social KPIs on the other. Let's imagine that your company has multiple subsidiaries, and those subsidiaries each have multiple different locations. Your organisational structure on Daato for that reason looks something like this:

![Image](../../99-source-freshdesk/assets/articles/103000317050/image-001.png)


Since you are already used to report on social KPIs, you are already collecting relevant HR numbers, e.g. number of employees, pay gap, etc., at the level of the subsidiaries, based on inputs from the locations. This means that it is not necessary to reach out to the locations for the social data, but reaching out to the subsidiaries is enough. Hence, for all data points that this applies to you select aggregate and would select subsidiaries here:

![Image](../../99-source-freshdesk/assets/articles/103000317050/image-002.png)

Let's assume that, at the same time, you have not been so active in collecting environmental data across your company yet. This means you will use Daato to collect many environmental KPIs across your company for the first time and, as a result, will have to collect e.g. energy or water consumption data from not just your subsidiaries, but also your locations, so that all inputs are aggregated to one sum at group level. To do so, for all data points that this applies to you select aggregate and would select Units / Locations here:

![Image](../../99-source-freshdesk/assets/articles/103000317050/image-003.jpeg)
