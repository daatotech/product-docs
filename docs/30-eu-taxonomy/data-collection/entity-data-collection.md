---
title: "Entity Data Collection"
module: "EU Taxonomy"
flow: "Data Collection"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/data-collection/103000306859-data-collection-from-entities.md"
---

# Entity Data Collection

## Purpose

Entity Data Collection lets a module manager collect EU Taxonomy eligibility, alignment, and financial information from selected entities. The setup is done inside an EU Taxonomy report, but the participating entities and their EU Taxonomy positions are prepared in Reporting structure.

## User Roles And Permissions

- Module managers and admins can create reports, configure data collection, start the report, and monitor the workflow.
- Entity managers can complete the assigned entity's EU Taxonomy pages once the workflow is in progress.
- Entity approvers can review submitted entity data and approve it or reopen it for corrections.
- Entity manager and entity approver positions are assigned in **Reporting structure** under **EU Taxonomy user assignments**.
- Request-only receivers can be invited as **Data provider** users. They are added to a specific entity under **Reporting structure** -> **Data providers**, not under **EU Taxonomy user assignments**.

## Entry Points

- Open **Modules** and select **EU Taxonomy**.
- In the EU Taxonomy left navigation, open **Reports** and click **Manage** on a report.
- If the report was created with **Collect data from subsidiaries and entities** set to **Yes**, the report opens with a **Data collection** step.
- Click **Start setup** to configure entity data collection.
- Use the global **Reporting structure** button before setup if the entity does not yet exist or needs EU Taxonomy positions.
- Use the entity's **Data providers** section when a user should receive explicit question-level requests without becoming an EU Taxonomy Entity Manager or Entity Approver.

## Main User Flow

1. In **Reporting structure**, create or edit the relevant entity.
2. Expand **EU Taxonomy user assignments** and assign Entity Managers and Entity Approvers.
3. If request-only contributors are needed, expand **Data providers**, choose the user, click **Add data provider**, and save the entity.
4. In EU Taxonomy **Reports**, create or open a report.
5. Choose entity data collection when creating the report.
6. In the Data collection step, click **Start setup**.
7. Review the **Scope** step. The collected scope is Eligibility, Alignment, and Financial Information.
8. In **Select entities**, select the reporting entities from the hierarchy table.
9. In **Select due date**, choose the deadline in the date picker.
10. In **Send**, review the checklist and click **Finish set up**.
11. On the report Data collection page, click **Start report** and optionally add a message.
12. Entity managers complete the entity report pages and submit their entity data for approval.
13. For question-level follow-up, click **Request data** on an assessment question, choose a receiver in **To**, set a due date, optionally add a message, and click **Send**.
14. Review sent requests from **Requests** -> **Sent**. The receiver can open the request from **Requests** -> **Received**, answer the requested datapoint, and submit it for sender review.
15. The sender opens the request from **Requests** -> **Sent** and clicks **Accept the answer** to include it in the report, or **Request correction** to send it back.

## System Behavior

- Setup creates a data collection workflow for the report and selected entities.
- The workflow is **Draft** after setup and becomes **In progress** only after **Start report** is clicked.
- The workflow page shows Status, Time left, Timeframe, More actions, entity filters, and a hierarchy table of selected entities.
- Selected entities become clickable once the workflow is in progress.
- Starting the workflow sends data collection notifications to assigned entity managers.
- Explicit requests are sender/receiver records. The sender-side detail page shows actions such as **Cancel request** and **Resend notification** while the request is pending. After the receiver submits, the sender can **Accept the answer** or **Request correction**.
- Data provider users can receive and answer explicit requests in **Requests**, but they do not get access to the EU Taxonomy module or Reporting structure from that role alone.

## Data Model

- The EU Taxonomy report stores a reference to the data collection workflow.
- The workflow stores selected entity IDs, due date, year/timeframe, workflow status, and per-entity statuses.
- The report stores step status for each selected entity: eligibility, minimum safeguards, alignment, financial information, and submit.
- Entity assignments are read from the Reporting structure entity, not from the report setup wizard.
- Request receiver eligibility is also read from the Reporting structure entity, including the **Data providers** section and inherited parent/child context.

## States And Statuses

- **No setup**: report shows setup guidance and **Start setup**.
- **Draft**: setup is complete, but the workflow has not been started.
- **In progress**: entity managers can enter data.
- **Approval/review**: entity data has been submitted and is waiting for approval.
- **Completed**: approved entity data is complete.

## Validation And Error Handling

- The entity selection step cannot continue until at least one entity is selected.
- The due date step cannot continue until the date picker contains a valid future date.
- The workflow cannot be started until setup is finished.
- Entity pages cannot be completed while required step information is incomplete.
- **Request data** cannot be sent until the sender selects a receiver in **To**. If a Data provider user is missing from the receiver list, add them to the entity under **Data providers** and save the entity first.

## Imports, Exports, And Integrations

- Entity data collection integrates with Reporting structure for entity selection and EU Taxonomy positions.
- Data request actions integrate with the global Requests area when users click **Request data** from an assessment question.
- The global Requests area separates **Received**, **Sent**, and **All** views and shows the EU Taxonomy module on request rows.
- The collected data feeds Analytics & Reporting once entity steps are completed.

## Notifications

- Starting the report notifies assigned entity managers that the workflow is ready.
- Explicit **Request data** actions notify the selected receiver and create a global request.
- Corrections and approvals update workflow/request statuses and can trigger further notifications. Live validation confirmed **Pending** after send, **Review** after receiver submission, and **Completed** after sender acceptance.

## Edge Cases

- Starting data collection does not automatically create rows in the global Requests table. Global Requests lists explicit **Request data** requests, not the workflow-start notification itself.
- If no entity exists, users must create it through **Reporting structure** before completing setup.
- Live validation found that the workflow-start success message still uses legacy terminology; documentation should use "entity managers".

## Source Evidence

- [Data collection from entities](../../99-source-freshdesk/content/eu-taxonomy/data-collection/103000306859-data-collection-from-entities.md)

## Code Exploration Checklist

- Data collection setup wizard validated in live UI.
- Workflow creation and start behavior reviewed in frontend and backend code.
- Entity assignment source validated in Reporting structure.

## Imported Freshdesk Content

### Data collection from entities

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000306859-data-collection-from-entities](https://daato.freshdesk.com/en/support/solutions/articles/103000306859-data-collection-from-entities)

**Involving Subsidiaries or Entities**

The first step in the taxonomy module is creating a taxonomy report. This is done under the “Reporting” menu item. By clicking on the “New Report” button, you can create your first taxonomy report.

> Video: [HeyGen video player](https://app.heygen.com/embeds/e5fb6973402f41c996c2ff50b7291283)

At this step, you will need to make an important decision: Do you want to collect data from subsidiaries, or do you already have all the necessary information at the group level? Here’s an explanation:

For example, if you don’t have any subsidiaries, or if all financial data (revenue, CapEx, OpEx), including that of any subsidiaries, is available at the group level and there is sufficient knowledge of the business activities of all companies, you can decide not to collect data from subsidiaries.
However, if you have subsidiaries whose financial data you do not have directly or subsidiaries with business activities that differ significantly from your own and for which you do not have detailed information, you should involve subsidiaries.

**Setting Up Entities**

If you plan to collect data from multiple entities for your taxonomy report or want to include them in your group taxonomy calculation, you will need to set them up in the organizational structure and assign managers and approval authorities.

**EU Taxonomy Assessment with Subsidiaries**

The process for conducting a taxonomy assessment involving subsidiaries closely mirrors the process described for the parent company, but several of the steps mentioned are not only performed at the group level but also by the subsidiaries. This includes, in particular, the steps related to taxonomy eligibility and alignment, as well as adding financial data. The minimum safeguards are answered at the group level.

The module utilizes the organizational structure, where you, as a user, can assign responsible managers (and optionally, approval authorities) for the taxonomy module in all entities. Once you select data collection from entities or subsidiaries at the start of the taxonomy module, these managers will receive queries after completing the minimum safeguards step to proceed with the following steps themselves:

- Taxonomy eligibility
- Taxonomy alignment
- Adding financial data

Afterward, the data inputs from the subsidiaries will be aggregated, giving you an automatic group-level overview of your taxonomy eligibility and alignment.

Structure of the Step Sequence at the Group Level:

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-001.png)

Setup of Data Collection, including Deadline and Selection of Entities:

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-003.png)

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-004.png)

Overview and initiation of data collection, including a message to all recipients:

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-006.png)

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-007.png)

The subsidiaries will then follow the workflow described above for the parent company level, determining taxonomy-eligible activities, assessing alignment, adding financial data, and sending their data back to you.

![Image](../../99-source-freshdesk/assets/articles/103000306859/image-008.png)
