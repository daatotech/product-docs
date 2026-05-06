---
title: "Prepare Data Collection"
module: "ESRS"
flow: "Reporting"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000316654-esrs-report-step-2-prepare-the-data-collection.md"
---

# Prepare Data Collection

## Purpose

It explains Step 2, where users assign responsibilities and choose data collection methods.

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

- [ESRS report, step 2: prepare the data collection](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000316654-esrs-report-step-2-prepare-the-data-collection.md)

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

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

### ESRS report, step 2: prepare the data collection

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000316654-esrs-report-step-2-prepare-the-data-collection](https://daato.freshdesk.com/en/support/solutions/articles/103000316654-esrs-report-step-2-prepare-the-data-collection)

After you have confirmed the scope of your report, you are ready to prepare the data collection.

> Video: [HeyGen video player](https://app.heygen.com/embeds/153202297bc54780a5acdb06a16ad732)

 Once you begin this step, you will see all the standards (e.g., E1, S1, G1, etc.), all disclosure requirements (e.g., BP-1, E1-1, etc.), and data points that you selected in Step 1 for the report, distributed across the four groups: General Disclosures, Environmental, Social, and Governance.

![Image](../../99-source-freshdesk/assets/articles/103000316654/image-001.png)

In the second step, you now have the opportunity to set up the data collection. You can do the following:

- **Assign** entire disclosure requirements to a colleague


  ![Image](../../99-source-freshdesk/assets/articles/103000316654/image-002.png)


  ![Image](../../99-source-freshdesk/assets/articles/103000316654/image-003.jpeg)
- Select a data point for "**manual**" data collection


  ![Image](../../99-source-freshdesk/assets/articles/103000316654/image-004.jpeg)
- Select a data point for "**aggregated**" data collection


  ![Image](../../99-source-freshdesk/assets/articles/103000316654/image-005.jpeg)

What do "**manual**" and "**aggregated**" data collection mean?

**Manual data collection** means that you either (1) open a data point and answer it yourself or forward it to a colleague, or (2) use Daato’s collaboration feature to collaborate with selected experts.

1. **Answering a data point yourself or requesting an answer from a colleague** This is useful if it’s a simple yes/no question that affects the entire organization. An example of this is ESRS 2 "(BP-1 5 a) What is the basis for preparing your sustainability statement? Was it prepared on a consolidated or individual basis?", where the answer is either "consolidated" or "individual". This question can typically be answered by one person at the group level—either by you or by requesting the answer from a colleague, as shown [here](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080945-how-to-request-data.md).
2. **Collaboration – Answering a data point together with selected experts** For qualitative questions, it may be necessary to gather input from multiple experts within the company, as they each possess specific knowledge that, when combined, provides the full answer to the respective data point. You can use Daato’s "collaboration" feature for this. An example of this is ESRS 2 "(GOV-5 36 a) Describe the scope, main features, and components of the risk management and internal control processes and systems that your organization applies to sustainability reporting." Here, it may be beneficial to collect input from two or three colleagues from the risk management team, each with different expertise. Each of them can contribute parts of the answer, and you can then summarize them into one final answer.

**Aggregated data collection** means that this data point is sent to a larger group of entities, e.g., all subsidiaries or all locations, along with all other data points selected for aggregated data collection. The recipient receives a request with all the data points selected for aggregated data collection and assigned to them. An example of this is ESRS 3-4 "(E3-4 28 a) Water consumption," which is sent to all entities, locations, etc., and then aggregated into one total based on all inputs.

Click on Aggregate, and you can also select different **consolidation circles**. You can send specific data points, e.g., environmental data, to a particular group or a specific level of units within the organizational structure, and send other data points to others.

The aggregation is based on the [organizational structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md) and assigned users. It allows data to be collected from various units simultaneously with one click, and the responses are automatically aggregated.

For each data point, you can also click the pencil icon to provide background information about the respective data point, which all potential recipients can then access and view, such as internal descriptions.

![Image](../../99-source-freshdesk/assets/articles/103000316654/image-006.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000316654/image-007.jpeg)


### **What’s next?**

Once you have reviewed all the standards, disclosure requirements, and data points and selected the data collection method, click on "Complete Step," and you can proceed to Step 3, where you can actually enter and collect the data.

![Image](../../99-source-freshdesk/assets/articles/103000316654/image-008.png)

**Can I still make changes to the assignments after starting data collection?**

Yes, but all ongoing queries will be stopped if step 2 is reopened. Therefore, it is important to carefully consider in this step who should be assigned and involved.

**If I want to enter answers myself, what should I do?**

Select manual data collection and assign yourself.

**If I assign multiple disclosure requirements to a person, will they receive a single or multiple notifications?**

After the assignment in Step 2, the person receives a single email informing them about multiple assigned disclosure requirements. However, once data collection starts in Step 3, they will receive a separate email for each assigned disclosure requirement.

**Who can be assigned to a DR?**

In ESRS Reporting Step 2, users with the roles Admin, ESRS Module Manager and ESRS Reporter can be assigned to a Disclosure Requirement and all users with these roles are listed and available to be selected in the window of the assignment.

**How do I handle data points that are automatically calculated when using aggregation?**

Allow the fields to be automatically calculated as they are, if possible, and enter the data in the specified order. This ensures that the system performs the calculations correctly. If necessary, automatic calculation can be deactivated and a value entered manually, but this cannot be undone.

For details and best practices, see the article on [automatic calculation and aggregation](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations.md).
