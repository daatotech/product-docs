---
title: "Automatic Calculations"
module: "ESRS"
flow: "Reporting"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations.md"
---

# Automatic Calculations

## Purpose

It explains automatically calculated datapoints in ESRS aggregation.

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

- [ESRS report, step 3 (1): Understanding Automatically Calculated Datapoints in Aggregations](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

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

### ESRS report, step 3 (1): Understanding Automatically Calculated Datapoints in Aggregations

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations](https://daato.freshdesk.com/en/support/solutions/articles/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations)

Some datapoints in the questionnaire are **automatically calculated** based on values entered in earlier datapoints. While this simplifies data entry and improves consistency, it can lead to confusion, especially when using an aggregation as data collection method, where values from multiple entities are combined.

This article explains how these calculations work and offers best practices to ensure smooth collaboration and accurate data outcomes.

**General behavior:**
Some datapoints are automatically calculated using values entered in previous datapoints. When a user clicks into one of these fields, a notification appears informing them that the value is automatically calculated.
At this point, the user can choose to deactivate the automatic calculation and enter a manual value instead. This action is **irreversible -**once deactivated, the system will no longer calculate the value, and only manual input will be possible.

In aggregation scenarios, the system **automatically adds** the values entered by the participating entities. These totals are then used for further automatic calculations (e.g. percentages, ratios). The **admin or module manager** can see both the individual inputs from each entity and the automatically calculated total. This setup helps provide transparency but can become confusing if users edit calculated values manually or in the wrong order.

How Aggregation Works:

- The system **automatically sums or combines** values from multiple participating entities.
- These totals are then used to calculate additional metrics (e.g., **ratios, percentages, averages**).
- Admins and module managers can view:- Each entity's **individual entries**
  - The **system-calculated total** across entities

**Aggregation of averages and weighted values:**
For certain datapoints - especially averages such as those used in **Gender Pay Gap** calculations - the system applies **weighted aggregation instead of simple averaging**. This means that entity-level values are not treated equally, but are combined based on their relative size (e.g. number of employees), ensuring that larger entities have a proportionate impact on the final result.

To enable this calculation, the required underlying data (such as employee headcount, including relevant breakdowns like gender) must be available and aggregated across the participating entities. The system uses these underlying values as weights to calculate a methodologically correct group-level result.

If this underlying data is missing, incomplete, or not part of the aggregation setup, the system cannot perform the weighted calculation. In such cases, the datapoint will not be calculated automatically and must be entered manually at group level to ensure accuracy.

**Best Practice Steps for users participating in an aggregation:**

1. **Follow the order of datapoints**
   Enter data in the sequence in which DPs are presented. This ensures that when a user reaches a datapoint with an automatic calculation, the necessary input values are already in place, allowing the system to calculate the value automatically. The user then only needs to review it.
2. **Avoid editing automatically calculated DPs**
   To avoid the irreversible cancellation of an automatic calculation, these DPs should be left as auto-calculated wherever possible.

Click "Cancel"

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-001.png)

Fill out Datapoints in order

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-003.png)

The automatic calculation will fill the value automatically

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-004.png)


#### **For Users Overseeing an Aggregation (e.g. Admins, Module Managers)**

1. **Wait for All Entities to Enter Data**- Ensure that each participating entity has completed inputs for all datapoints that feed into auto-calculated fields.
2. **(Optional) Mark Dependent Datapoints as “Complete”**- This can help freeze values and prevent accidental changes after calculations are performed.
3. **Check for Auto-Calculated Totals**- Once all inputs are in, the system will automatically calculate the totals **unless a field has been manually overridden**.

Review the answers

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-005.png)

Values are automatically added

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-006.png)

![Image](../../99-source-freshdesk/assets/articles/103000360441/image-007.png)
