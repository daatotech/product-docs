---
title: "ESRS Request Handling"
module: "ESRS"
flow: "Reporting"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module/103000342185-guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module.md"
---

# ESRS Request Handling

## Purpose

This page explains how ESRS-related requests appear in the shared **Requests** area and how that differs from the ESRS report workflow itself.

Live validation on 2026-05-06 confirmed that **Requests** is a global workspace with **Received**, **Sent**, and **All** tabs. It is not an ESRS-only inbox. Starting data collection in `ESRS Live Validation 2026-05-06 Report` without assigned ESRS recipients did not create visible ESRS request rows, which matches the implementation: explicit request rows are created only when the workflow has assigned contributors, collaborators, or data providers to notify.

## User Roles And Permissions

Admin and ESRS module manager users can see and manage broader ESRS request work. ESRS reporters, entity managers, entity approvers, and data providers see request work according to their assignment and whether they are the sender, recipient, reviewer, or approver.

Entity responsibilities are assigned in **Reporting structure** under **CSRD / ESRS user assignments**. They should not be described as user-management roles: an entity manager for one entity is not automatically an ESRS module manager.

## Entry Points

Use **Requests** to review received, sent, and all request work. Use **Modules** > **ESRS** > **Reporting** to start ESRS data collection, **Reporting structure** to assign entity responsibilities, and **Users** to invite module users or request-only data providers.

## Main User Flow

1. Prepare the report scope in **Determine scope**.
2. Assign disclosure requirements, datapoints, entities, contributors, or collection methods in **Setup data collection**.
3. Start data collection from **Collect & enter data** and optionally add a due date and message.
4. Recipients receive request work only when there is a concrete assignment for them.
5. Recipients open **Requests** > **Received** to answer request work.
6. Request senders use **Requests** > **Sent** to review responses, accept them, ask for correction, or cancel where their permissions allow.
7. Users with broader request visibility use **Requests** > **All** to monitor module request work they are allowed to access.

## System Behavior

ESRS data collection starts from the reporting workflow, not from the global **Requests** page. The backend updates the report's data collection workflow and creates collaborator request records only when there are collaborator ids or assigned recipients.

In the live test, the Simplified Draft report moved from **Determine scope** to **Setup data collection** and then to **Collect & enter data**. Because no ESRS assignees or entity-level recipients were attached, the report immediately showed its disclosure groups as complete and no ESRS rows appeared in **Requests**.

## Data Model

Core records are the ESRS disclosure report, disclosure requirements, datapoint definitions, data collection workflow, assigned users or collaborators, request records, comments, attachments, reporting entities, and source report references.

## States And Statuses

The **Requests** area separates **Received**, **Sent**, and **All**. Request actions depend on the user's relationship to the request: answering a received request is different from reviewing or cancelling a sent request.

The related ESRS reporting workflow uses **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**. Reporting steps use **not started**, **in progress**, **locked**, and **completed**.

## Validation And Error Handling

Starting data collection without assignments is allowed, but it may not create actionable request rows. Request recipients can only answer work assigned to them. Review actions such as accepting, correcting, or cancelling depend on request ownership and permissions.

## Imports, Exports, And Integrations

Requests can include manual responses, uploaded supporting documents, comments, and forwarded or correction workflows where enabled. Request handling is integrated with ESRS data collection but displayed in the global **Requests** area.

## Notifications

Starting data collection can create workflow notifications and requests. Explicit request rows appear under **Requests** only when there are assigned contributors, collaborators, or entity recipients. Starting the live validation report without ESRS assignees did not create visible ESRS request rows.

## Edge Cases

Do not describe **Requests** as an ESRS-only area. It is global and can contain rows from EU Taxonomy, CO2, ESRS, and other modules. Do not describe entity managers as global module managers. Do not assume that a DMA or Gap Analysis import option appears for every ESRS version; the live Simplified Draft Gap Analysis creation did not show the optional DMA selector.

## Source Evidence

- [Guide to Handling Requests in EQS Sustainability Cockpit – ESRS Module](../../99-source-freshdesk/content/esrs/guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module/103000342185-guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module.md)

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

### Guide to Handling Requests in EQS Sustainability Cockpit – ESRS Module

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000342185-guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module](https://daato.freshdesk.com/en/support/solutions/articles/103000342185-guide-to-handling-requests-in-eqs-sustainability-cockpit-esrs-module)

1. About EQS Sustainability Cockpit

Daato is a sustainability management software that helps companies comply with regulatory requirements such as CSRD, EU Taxonomy, CO₂ footprint reporting, LkSG, and the EU Corporate Sustainability Due Diligence Directive (CSDDD).

The ESRS module  supports companies in collecting, managing, and reporting sustainability data in accordance with the European Sustainability Reporting Standards (ESRS). Companies may request data from external data providers to ensure compliance with ESRS disclosure requirements.

2. Where to Find Your Requests

Step 1: Log into EQS Sustainability Cockpit

- You will receive an email notification when a new request is available.

- Click the link in the email to access the request directly.


  ![Image](../../99-source-freshdesk/assets/articles/103000342185/image-001.png)

Step 2: Access the Request

- Follow the link that takes you to the portal.
- Enter your email address, which has already been registered in the system under your data provider profile by our customer, and click Continue.

![Image](../../99-source-freshdesk/assets/articles/103000342185/image-002.png)

- For the first login, a one-time code will be sent to you via email, which you need to enter.

- Now, set your password and use it for future logins.

![Image](../../99-source-freshdesk/assets/articles/103000342185/image-003.png)

- Open the ESRS Module > Requests section in EQS Sustainability Cockpit.

- Here, you will find all open, completed, or planned requests.

Step 3: Respond to the Request

- Review the requested information.

- Fill in the required data fields or upload necessary documents.

- Click Save & Submit to complete the request.

3. Type of Requests You May Receive

Double Materiality Survey Requests

- Companies may request specific sustainability-related data that aligns with ESRS reporting requirements.

Your tasks: ✔ Provide the requested data by filling out the required fields in EQS Sustainability Cockpit.

? Upload supporting documents, if applicable.

? Forward the request to a relevant colleague if necessary.

? Once submitted, the data will be reviewed by the requesting company.

![Image](../../99-source-freshdesk/assets/articles/103000342185/image-004.png)


![Image](../../99-source-freshdesk/assets/articles/103000342185/image-005.png)

Frequently Asked Questions:

? Can I modify a completed request?

→ Contact us at support@daato.com .

? Can I invite colleagues to respond?

→ Yes, you can forward requests via the Actions Menu.

? What is the deadline for responding?

→ The deadline is specified in the request.

5. Contact & Support

It is recommended that suppliers contact the company that sent the request first if they need further clarification or assistance in fulfilling the requirements.

? Email: [support@daato.com](mailto:support@daato.com)

? More information: [Helpcenter](https://daato.freshdesk.com/de/support/home)

Thank you for your cooperation!

Your EQS - Team
