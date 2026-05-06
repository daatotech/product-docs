---
title: "EU Taxonomy Overview"
module: "EU Taxonomy"
flow: ""
status: code-and-live-validated
source_count: 0
source_articles: []
---

# EU Taxonomy Overview

## Purpose

The EU Taxonomy module supports the creation, collection, assessment, analysis, and export of EU Taxonomy reports. Users can create a report for one reporting year, decide whether data is collected centrally or from entities, assess taxonomy eligibility and alignment, collect financial information, and produce analytics or exportable report output.

## User Roles And Permissions

- Access to the module is controlled by EU Taxonomy module permissions.
- Admins can access the module and manage users globally.
- EU Taxonomy Module Managers can create and manage reports, start and complete data collection, view group-level and entity-level information, send EU Taxonomy data requests, and manage EU Taxonomy positions in Reporting structure.
- EU Taxonomy Module Approvers can review EU Taxonomy information and participate in approval/correction workflows, but do not manage entity positions.
- EU Taxonomy Entity Managers and Entity Approvers work on assigned entities. Their entity positions are assigned in Reporting structure, not in User management.
- Data providers can receive and answer data requests from the global **Requests** area. They do not get EU Taxonomy module access unless they also have a module or entity role.

## Entry Points

- Open the module from the global **Modules** button and choose **EU Taxonomy**.
- Inside the EU Taxonomy module, the left module navigation contains **Launchpad**, **Reports**, and **Accounting standards**.
- Entity setup and EU Taxonomy entity positions are reached from the global **Reporting structure** button.
- Request recipients who are not EU Taxonomy entity managers or approvers are added from **Reporting structure** by editing the entity and expanding **Data providers**.
- Explicit data requests are reviewed from the global **Requests** button, which has **Received**, **Sent**, and **All** tabs.
- User role assignment is reached from the global **Users** button. The **Add** drawer can assign a user a global role or a **Module Specific** role for EU Taxonomy, but entity positions are still configured in Reporting structure.

## Main User Flow

1. Open **Modules** and select **EU Taxonomy**.
2. Use **Reports** to create a new report. The report modal asks for **Title**, **Year**, whether to **Collect data from subsidiaries and entities**, and optionally a previous report. Selecting a previous report links it for year-over-year comparison in Analytics & Reporting; it does not copy the previous report's setup or answers.
3. If data is collected from entities, create or update the relevant entities from **Reporting structure** and assign EU Taxonomy Entity Managers and Entity Approvers under **EU Taxonomy user assignments**. Add request-only contributors under **Data providers** if they should appear in the **Request data** receiver picker.
4. In the report, open **Start setup** in the Data collection step and complete the four-step setup: **Scope**, **Select entities**, **Select due date**, and **Send**.
5. Start the report from the Data collection page with **Start report**. Assigned entity managers receive the data collection workflow.
6. Entity contributors complete the entity pages: **Eligibility**, **Minimum safeguards**, **Alignment**, **Financial Information**, and **Submit**.
7. Module managers and approvers review the workflow status, request corrections when needed, approve completed entity data, and then use **Analytics & Reporting** for the final output.

## System Behavior

- Creating a report stores its name, year, creator, collection mode, optional previous report, and initial step statuses.
- If a previous report is selected, Analytics & Reporting can use it to fill previous-year taxonomy-aligned proportion values in the Taxonomy table. The system matches activities from the selected previous report to activities in the current report and uses the previous report's financial and assessment data for the comparison values.
- If the report is created with entity data collection, the report starts with a Data collection step. Entity-level report pages are created only after setup selects entities and a due date.
- If the report is created for parent-company-only data entry, the system creates a single internal entity context named `my_taxonomy` and opens the assessment pages directly.
- The Data collection setup reads entities from Reporting structure and creates or updates a data collection workflow with selected entity IDs and due date.
- Explicit EU Taxonomy data requests are created from assessment questions by clicking **Request data**. The **To** picker lists eligible receivers from the entity's data providers and relevant module/entity assignments. Those requests appear in the global Requests area and are linked to the EU Taxonomy module.

## Data Model

- An EU Taxonomy report stores report-level metadata, collection mode, financial information options, report step statuses, selected data collection workflows, and an optional reference to a previous report.
- Data collection workflows store participating entities, due dates, workflow status, entity status, and entity report IDs.
- Entity records store module-specific assignments, including EU Taxonomy manager and approver positions, plus data providers who can receive explicit data requests for that entity.
- Assessment data is stored by report, entity, activity, topic, and step. Financial information is stored separately from eligibility, minimum safeguards, and alignment answers.
- Requests store requester, receiver, request type, module, report/page context, due date, status, messages, and referenced data points.

## States And Statuses

- Report setup starts with Data collection as **Not started**.
- A data collection workflow is **Draft** until the module manager clicks **Start report**.
- Once started, workflow and entity statuses move to **In progress**.
- Entity submissions can move through approval/correction and become **Completed**.
- Individual EU Taxonomy steps use statuses such as **notStarted**, **inProgress**, and **complete**.
- Explicit data requests use request statuses such as **Pending**, **Review**, **Completed**, **Rejected**, and **Canceled**. Live validation confirmed the normal path: sent requests start as **Pending**, move to **Review** after the receiver submits an answer, and become **Completed** after the sender clicks **Accept the answer**.

## Validation And Error Handling

- Report creation requires a title, a valid year, and a Yes/No choice for entity data collection.
- Data collection setup requires at least one selected entity and a due date before it can be sent.
- The due date picker only enables the next step after a valid future date is selected.
- Entity-level steps cannot be completed while required answers or financial inputs are missing.
- Request sending requires a recipient and due date; the **Send** button stays disabled until required details are present.
- A data-provider user must be added under the entity's **Data providers** section before they appear as a request receiver for that entity.
- The previous report selection must point to an existing EU Taxonomy report. If no previous report is selected, previous-year comparison columns remain empty where they depend on that link.

## Imports, Exports, And Integrations

- **Accounting standards** supports classification setup for booking data used in financial information.
- Financial information can be entered manually or through booking-level data, depending on the selected mode.
- **Analytics & Reporting** provides dashboard-style results and export of the Taxonomy table. If the report is linked to a previous report, the Taxonomy table can include comparable previous-year alignment proportions.
- Request notifications and workflow notifications are sent by email and shown through the in-app notification system.

## Notifications

- Starting a data collection workflow notifies assigned entity managers that they need to provide information.
- Sending a **Request data** request creates an outgoing request and notifies the receiver.
- Request answers, corrections, cancellations, and review actions update the request status and can trigger notifications. Accepting an answer includes the submitted value in the report.
- Live validation showed that some notification copy still uses legacy terminology; documentation should use "entity managers" because the product model is based on entities.

## Edge Cases

- The EU Taxonomy Launchpad is available before any report exists, but it shows an empty state until a report is created.
- Live validation found that the empty EU Taxonomy Launchpad currently says "Track your progress of ESRS reporting"; this appears to be reused copy and should not be copied into user-facing EU Taxonomy documentation.
- User management displays a user's entity assignments in the Users table, but assignment changes are made in Reporting structure.
- The embedded data collection Requests sub-tab is ESRS-specific. EU Taxonomy requests are managed through the global Requests area after they are sent from assessment questions.

## Source Evidence

- No Freshdesk source article mapped yet.

## Code Exploration Checklist

- Frontend routes validated in `apps/frontend/src/main.tsx` and `apps/frontend/src/app/routes/Modules/euTaxonomy`.
- Backend report and workflow behavior validated in `apps/api/src/app/eu-taxonomy/taxonomy`.
- Permissions validated in `libs/helpers/src/lib/permissions.ts`.
- Live UI validated on `hop-ass.daato.io` on May 6, 2026.
