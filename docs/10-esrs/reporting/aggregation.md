---
title: "Aggregation"
module: "ESRS"
flow: "Reporting"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000375289-esrs-report-step-3-1-understanding-aggregation.md"
---

# Aggregation

## Purpose

It explains aggregated datapoints and entity-level data collection.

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

- [ESRS report, step 3 (1): Understanding Aggregation](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000375289-esrs-report-step-3-1-understanding-aggregation.md)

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

### ESRS report, step 3 (1): Understanding Aggregation

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000375289-esrs-report-step-3-1-understanding-aggregation](https://daato.freshdesk.com/en/support/solutions/articles/103000375289-esrs-report-step-3-1-understanding-aggregation)

Aggregation is a key function in data collection, especially when data from multiple entities (e.g., sites, subsidiaries, or departments) needs to be gathered and combined into a consolidated response at the group level. This article explains in detail how aggregation works, the roles and steps involved, and how to correctly finalize qualitative and quantitative data points.

**What is aggregation, and when is it worthwhile?**

Aggregation involves sending a data point to multiple organizational entities so they can manage it for their own purposes. The inputs are then combined into a final response. Depending on the data point type, this can be done:

- **automatically** (e.g., for totals, averages),
- **with AI support** (text summaries),
- **or manually** (e.g., for multiple-choice or qualitative text fields).

Aggregation is set up in step 2 of the reporting process. Further details on the general data collection setup can be found in [this article](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000316654-esrs-report-step-2-prepare-the-data-collection.md).

Whether aggregation is useful depends on whether data is to be queried in a structured manner from different entities. Different data points can be assigned to different groups – for example, environmental data can be sent only to production sites, while social data is sent to all entities. Further information on using consolidation groups can be found [here](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000317050-esrs-report-step-2-2-different-consolidation-circles.md).

**Aggregation and Organizational Structure**

Aggregation is based on the organizational structure stored in the system. Only entities assigned to an aggregated data point receive the respective request. An Entity Manager must be defined for each unit.

- This is the responsible contact person for the entity,
- receives the aggregated request via email,
- can enter data or forward it to another Data Provider.

Defining the Entity Manager within the Organizational Structure:

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-001.png)

Setting up an Aggregation in step 2:

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-002.png)

**Procedure for Entity Managers**

Once data collection is fully set up, step 2 is completed, and data collection has started in step 3, Entity Managers automatically receive their requests. They each have restricted access to the part of the report that pertains to their entity.

Entity managers see:

- an overview of the data points to be completed, sorted by disclosure requirements
- the data point to be completed
- all information provided by the module manager/admin (attachments, definitions, notes)

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-003.png)

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-004.png)

Entity managers can respond to all assigned data points or delegate them to colleagues.

If an entity has sub-entities (e.g., "Evergreen Solutions Germany" with locations in "Berlin" and "Hamburg"), the higher-level Entity Manager can see the progress of its sub-entities. They can view their data, but can only edit it if they are also listed as the Entity Manager for that sub-entity.


```
Important: Only Entity Managers can enter data for their respective entity in the aggregation. This also applies to Admins.
```

To enter additional data for the entire entity (e.g., Evergreen Solutions Germany), use the "Own Data Collection" section.

A data point is considered complete once it has been filled in and marked as "Completed." From this point on, the entities response is visible to Module Managers and Admins. However, the entire request cannot be submitted until all data points within the aggregation request are complete. If entity approval is required (by an ESRS Approver within the entity), the status will then change to "Approval"; otherwise, it will change to "Completed."

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-005.png)

**Role of HQ / Module Manager / Admin**

Once entity responses have been received, the person responsible for the report or disclosure requirement at the group level can review them and monitor progress via "**View aggregation progress**." The progress bar shows how many entities have fully completed their requests. An entity is only considered complete when all assigned data points have been finalized and the data has been submitted.

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-006.png)

The Module Manager or report owner should then review and consolidate the entity responses. The overview directly within the respective data point under "**View progress**" is suitable for this purpose.

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-007.png)

The data point shows:

- the final response field at the group level,
- below it, all aggregated responses from the individual entities.

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-008.png)

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-009.png)

**Quantitative Data Points**

Quantitative inputs (e.g., sums or percentages) are automatically combined into a final answer. The responsible person only needs to check the plausibility and close the data point.

**Note**: Some quantitative data points include additional automatic calculations or weighted aggregations – details can be found [here](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations.md).

**Qualitative Data Points**

For qualitative data points, a consolidated answer must be created from the individual responses. The final answer field is initially empty.

There are three ways to combine the responses:

- "**Copy all inputs**" – all individual responses, including their names, are copied into the final field.
- **Manual summary** – useful when a separate, summary answer is to be formulated.
- **Manual selection** – selection fields and checkboxes must always be selected manually.

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-010.png)

![Image](../../99-source-freshdesk/assets/articles/103000375289/image-011.png)


```
Important: Without a final answer, the data point is considered incomplete. Aggregation only collects the inputs – the final decision on how a data point is answered always rests with the report owner.
```

**Inclusion in Step 4 – Reporting paragraph**

In the reporting section of the disclosure requirement in Step 4:

- Only the final group response is displayed,
- Entity responses are no longer visible,
- The AI function uses only the finalized response at the group level.

This ensures that the report outputs a clear, authorized, and consolidated response.

**Best Practices for Successful Aggregation**

- **Provide clear definitions** so that all entities understand what data is being requested.
- **Select appropriate consolidation groups** to collect data in a targeted manner.
- **Assess the relevance**: Consider not aggregating qualitative data points, but rather processing them directly at the group level or via collaboration.
- **Don't forget finalization**: Aggregation gathers data; report owners make the final decisions.

**![Image](../../99-source-freshdesk/assets/articles/103000375289/image-012.png)Is aggregation like a collaboration request?**

There are similarities, but also important differences.

**Similarities:**

- A responsible person ultimately decides on the final response.

**Differences:**

- Aggregation occurs along the organizational structure.
- The request is more scalable and systematic.
- Quantitative data is automatically consolidated.
- Collaboration is a manual, individually addressed request.
