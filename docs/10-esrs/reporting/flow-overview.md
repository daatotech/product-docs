---
title: "ESRS Reporting Flow Overview"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000305052-how-to-get-started-with-esrs-reporting.md"
  - "docs/99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000392641-export-step-1-selections.md"
---

# ESRS Reporting Flow Overview

## Purpose

It summarizes the current ESRS reporting workflow from report creation to final disclosure writing.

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

- [How to get started with ESRS reporting](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000305052-how-to-get-started-with-esrs-reporting.md)
- [Export Step 1 Selections](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000392641-export-step-1-selections.md)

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

### How to get started with ESRS reporting

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000305052-how-to-get-started-with-esrs-reporting](https://daato.freshdesk.com/en/support/solutions/articles/103000305052-how-to-get-started-with-esrs-reporting)

In the ESRS module on Daato, you can perform the double materiality analysis, complete a gap analysis and then collect and report ESRS data.

**This article**is about how to get through the data collection and prepare your sustainability report e.g. **after** completing your Double Materiality assessment, as describe [here](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000304368-how-to-get-started-with-the-dma.md).

Before you get started with the ESRS data collection and reporting, take another look at the relevant roles in the ESRS module [here](../../99-source-freshdesk/content/general-settings-and-configuation/general-user-management/103000086168-access-and-understand-the-user-management-panel-the-roles.md).

**Launchpad**

In the ESRS module, we will once again guide you through the various steps to achieve your audit-ready CSRD sustainability report with the help of our launchpad. In the rest of this article, we will introduce you to the various steps. Here you can also see how the ESRS module is structured on Daato:

> Video: [HeyGen video player](https://app.heygen.com/embeds/fb5ec044ab8e4a7d82638677bed079f2)

**Determining the reporting boundaries**

A key challenge before starting the ESRS reporting process, including [double materiality](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md), is to ensure that all relevant data can be collected, analysed and reported consistently across the Group, including from all entities such as subsidiaries, business units or locations.

To do this, the reporting company must define the scope of reporting and decide whether to prepare a[consolidated or an individual report](../../99-source-freshdesk/content/esrs/esrs-overview/103000305399-consolidated-or-individual-reporting-how-to-set-it-up.md). You can read here how to make this decision and what impact this has in our software. At Daato, we support you by setting up your [organisational structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md), assigning responsible colleagues, creating common definitions and setting up approval workflows. This way, all data from each necessary stakeholder can be collected in a consistent manner at the touch of a button. This is how it works in the software:

> Video: [HeyGen video player](https://app.heygen.com/embeds/30d45bbed6a140039bf63976551747d8)

**Double Materiality Assessment**

After setting up the reporting boundaries, [here is the guide](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000304368-how-to-get-started-with-the-dma.md) how you conduct your Double Materiality Assessment.

**ESRS reporting with Daato**

Once the reporting boundaries have been clarified and you have completed (or imported) your Double Materiality Assessment, you are ready to start reporting. This is divided into three steps in Daato:

1. Selection of disclosure requirements
2. Preperation of data collection
3. Data collection
4. Reporting

Here you can see the steps involved in data collection and reporting:

> Video: [HeyGen video player](https://app.heygen.com/embeds/d7d98e693b3a4b7694f13fa2ec062f84)

**Step 1: Selecting the disclosure requirements**

Next, the first step of the actual report process is to determine the scope of your report, i.e. which standards, disclosure requirements (DRs) and data points (DPs) should be included. This should be based on the results of the double materiality analysis. If you have concluded that a sustainability topic is material as a result of your DMA, you should disclose information in accordance with all DRs that relate to that specific sustainability topic in the relevant thematic ESRS. If not, then you can exclude non-material elements.

You should also make additional company-specific disclosures if the material sustainability topic is not covered by an ESRS or is not covered with sufficient granularity. On 18 June 2024, EFRAG published a document that provides detailed guidance on the links between the sustainability topics in the DMA and the DRs and DPs.

The following figure shows how this works:

![Image](../../99-source-freshdesk/assets/articles/103000305052/image-001.png)

On Daato, all disclosure requirements and data points are automatically activated or deactived based on the results of the materiality analysis in order to meet the requirements of the ESRS. The selection of disclosure requirements is made automatically as soon as the DMA is linked to the newly created ESRS report.

Nevertheless, this first step is relevant even if you have carried out the materiality analysis with Daato and benefit from the automatic transfer because you can also

- Add company-specific information
- Apply phase-in provisions or determine for which disclosure requirements you may not have information and exclude them
- Assign certain standards or disclosure requirements to colleagues and thus assign responsibility

If you have not done your Double Materiality Assessment with Daato, you can use this step to reflect its results on the tool by using the Activate / Deactivate toggles to include or exclude standards, disclosure requirements or even data points from the report.

As soon as you start this step, you will see all the standards (e.g. E1, S1, G1, etc.), all disclosure requirements (e.g. BP-1, E1-1, etc.) and data points distributed into the four groups General Disclosures, Environmental, Social and Governance. We at Daato have transferred all ESRS data points to our software and now offer you various options for completing them. The completeness of the data points on Daato's software has been confirmed by the auditor Rödl & Partner.

You can see how it all works here:

> Video: [HeyGen video player](https://app.heygen.com/embeds/96bb0308e066465c895e90402eba7519)

> Video: [HeyGen video player](https://app.heygen.com/embeds/eeb59c30f0de41639336a8261f9ea63b)

Once you have completed your work in this first step, you can close the step and start the next step. You can reopen the step at any time, but you should bear in mind that if you make changes to the (de)activation of the disclosure requirements at a later date, you may lose data for disclosure requirements that you later exclude.

**Step 2: Preparation of the data collection**

Once you have confirmed the scope of your report, you are ready to prepare the data collection. As soon as you start this step, you will see all the standards (e.g. E1, S1, G1, etc.), all disclosure requirements (e.g. BP-1, E1-1, etc.) and data points that you chose to include in the report in Step 1 distributed into the four groups General Disclosures, Environmental, Social and Governance.

In the second step, you now have the possibility to set up the data collection. You can now do the following things:

- **Assign** entire disclosure requirements to one of your colleagues
- Select a data point for "**Manual**" data collection
- Select a data point for "**Aggregated**" data collection

What do "**Manual**" and "**Aggregated**" data collection mean, you might ask yourself.

"**Manual**" data collection means that you either (1) open a data point and just answer it yourself or send it to one colleague (2) use Daato's collaboration feature to collaborate with selected experts.

1. **Answering a data point by yourself or request answer from one colleague**This can be appropriate when the data point is just a single "Yes / No"-question, for example, that affects the whole organisation.
   The prime *example* is ESRS 2 "(BP-1 5 a) What is the basis for preparation of your sustainability statement? Has it been prepared on a consolidated or individual basis?", where the answer is either "Consolidated" or "Individual". This can be answered by one person, usually at group level, either yourself or you request it as shown [here](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080945-how-to-request-data.md) from a colleague.
2. **Collaborate - Answering a data point together with selected experts**For qualitative questions in particular, it may be necessary to collect input from several experts from the company, as they all have certain knowledge that, in its entirety, will then provide the answer to the respective data point. You can use the "Collaborate" feature on Daato for this purpose.
   The prime example is ESRS 2 "(GOV-5 36 a) Please describe the scope, main features and components of risk management and internal control processes and systems that your organisation applies in relation to sustainability reporting". Here it can be relevant to request inputs from 2 or 3 colleagues from the risk management team who have different types of expertise, and all of them can provide bits and pieces of the answer to you, and you can then summarize it to one "final" answer.

"**Aggregated**" data collection means that this data point will be sent to a larger group of e.g. entities (all subsidiaries, all locations) at once with all other data points that are selected for "aggregated" data collection. This means the receiver receives one request with all the data points selected for aggregated data collection and assigned to him. The prime example is ESRS 3-4 "(E3-4 28 a) Water consumption", which is best sent to all entities, locations, etc. and then aggregated to one sum based on all inputs.

The aggregation draws on the [organisational structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md)and the users assigned to it. It enables data collection from various units at once, with one click, and aggregates the responses automatically.

Once you have gone through all standards, disclosure requirements and data points and chosen the data collection method, click on "Complete step" and you can move on to Step 3, where you can actually enter and collect the data.

> Video: [HeyGen video player](https://app.heygen.com/embeds/f1207cb4c63d499faf3a7e7bfd6506b8)

> Video: [HeyGen video player](https://app.heygen.com/embeds/c3e18701ce504611881f4ab1f5266bbe)

**Step 3: Data collection**

As soon as you have completed the preparatory process in Step 2 and set everything up, you can start the data collection by setting a due date and drafting a message to all receivers. Then you can actually launch the data collection and requests (via email notifications) are sent directly to everyone that you assigned to the entities that you are collecting data from, who then respond to them. You will receive a notification as soon as the feedback has been submitted.

In this video, you can see how the entire process works:

> Video: [HeyGen video player](https://app.heygen.com/embeds/32c3d84ea41c4e98b10741cbbaf7919b)

> Video: [HeyGen video player](https://app.heygen.com/embeds/a8377a6f14734c0eb12a6163cd6f93a6)

> Video: [HeyGen video player](https://app.heygen.com/embeds/63162add40ae4fcc9f44b2c553f1c231)

Throughout the process, it is important that you or your colleagues mark the data points as completed as soon as you have answered them so that you can view your progress at any time. You can also use our filter function in the table to quickly see which data points have not yet been answered, for example.

**Step 4: Reporting**

Once all data points have been marked as "Completed", you can finalise Step 2: Data collection and start creating the report. You can also start this step even if you have not yet completed all the data points.

You will now see a table with all the disclosure requirements for which you can now create your respective report paragraphs. To do this, you can use the help next to the window for the report paragraph to consult the data collected in the previous step, take another look at the disclosure requirement, view a checklist provided by Daato or use our guidance to help you. You can also upload documents for audit purposes.

> Video: [HeyGen video player](https://app.heygen.com/embeds/22f511b3dfb742979a04c1383cedca56)

In addition to the option of writing the report paragraphs yourself, on Daato you also have the option of being supported by our artificial intelligence. This is how it works:

> Video: [HeyGen video player](https://app.heygen.com/embeds/593c379de0da49cfa2c8c3d60e0a9871)

Once you have created all the report paragraphs, you can download the report in Word format by clicking on the "Export report" button. The document not only contains the report paragraphs you have created, but also the data points and tables to be included in the report in accordance with ESRS.

> Video: [HeyGen video player](https://app.heygen.com/embeds/1590aa32dff84b9c90360976b6f7f7a4)

### Export Step 1 Selections

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000392641-export-step-1-selections](https://daato.freshdesk.com/en/support/solutions/articles/103000392641-export-step-1-selections)

## Overview

A feature in the **CSRD / ESRS Reporting module** that allows users to **export the selections made in Step 1: Determine Scope**.

This export provides a structured overview of the **disclosure requirements selected or excluded during the scope determination process**. It helps teams document decisions, share scope selections with internal stakeholders, and support audit or review processes.

The export can be accessed directly from the **“More actions”** menu in the reporting workflow.


## Where to Find the Feature

1. Navigate to **CSRD / ESRS → Reporting**.
2. Open the relevant **reporting year**.
3. In **Step 1: Determine scope**, click **More actions** in the top-right corner.
4. Select **Export Step 1 selections**.

![Image](../../99-source-freshdesk/assets/articles/103000392641/image-001.png)


The system will generate a file containing the selected and excluded disclosure requirements from Step 1.


## What the Export Includes

The exported file provides an overview of the scope definition, including:

- Selected **ESRS disclosure requirements**
- Excluded disclosure requirements
- Scope decisions made during **Step 1: Determine scope**
- Structured data for **internal documentation or review**

This helps organizations maintain transparency in how the **ESRS reporting scope was determined**.


## When to Use This Feature

The **Export Step 1 selections** function is useful for:

- Documenting scope decisions internally
- Sharing scope selections with internal teams or consultants
- Supporting audit preparation and verification processes
- Tracking scope decisions across reporting cycles
