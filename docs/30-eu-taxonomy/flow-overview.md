---
title: "EU Taxonomy Flow Overview"
module: "EU Taxonomy"
flow: ""
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/how-to-get-started/eu-taxonomy/103000304370-how-to-get-started-with-the-eu-taxonomy-module.md"
---

# EU Taxonomy Flow Overview

## Purpose

This page describes the end-to-end EU Taxonomy workflow as users experience it in the product: report creation, optional entity data collection, eligibility and alignment assessment, financial information entry, submission and approval, analytics, and export.

## User Roles And Permissions

- Module-level access is controlled by EU Taxonomy roles and permissions.
- Report creation and data collection setup require a module manager or an admin-equivalent user.
- Entity work is performed by users assigned to EU Taxonomy positions on the relevant entity in Reporting structure.
- Request-only contributors can be invited as **Data provider** users, but they must also be added to the relevant entity's **Data providers** section before they can receive EU Taxonomy question requests.
- User management is used to invite users and assign global or module-specific roles; it is not where entity manager or entity approver positions are assigned.

## Entry Points

- Use the global **Modules** button and select **EU Taxonomy**.
- Use the EU Taxonomy left navigation to move between **Launchpad**, **Reports**, and **Accounting standards**.
- Use **Reports** to create or open a report.
- Use **Reporting structure** to create entities and assign EU Taxonomy positions before starting entity data collection.
- Use **Reporting structure** -> entity details -> **Data providers** to add users who should receive data requests without EU Taxonomy module access.
- Use **Requests** to review requests that were sent from EU Taxonomy assessment questions.

## Main User Flow

1. Open **EU Taxonomy** from **Modules**.
2. From **Reports**, click **Create report** or **New report**.
3. Enter **Title** and **Year**, choose whether the report collects data from entities, and optionally choose a previous report for year-over-year comparison in Analytics & Reporting.
4. If collecting from entities, prepare entities in **Reporting structure**. Use **EU Taxonomy user assignments** to add Entity Managers and Entity Approvers, and use **Data providers** for request-only recipients.
5. In the report's Data collection step, click **Start setup**.
6. Review the **Scope**, select entities, select a due date, and click **Finish set up**.
7. Start the report with **Start report**. The workflow changes from **Draft** to **In progress**.
8. Assigned users complete **Eligibility**, **Minimum safeguards**, **Alignment**, **Financial Information**, and **Submit** for their entities.
9. For specific missing answers, use **Request data** on an assessment question. Choose an eligible receiver in **To**, set the due date, optionally add a message, and click **Send**.
10. The request appears in **Requests** -> **Sent** for the sender as **Pending** and in **Requests** -> **Received** for the receiver.
11. Request receivers answer and submit the requested datapoint. The request moves to **Review** for the sender.
12. Senders review the response and either click **Accept the answer** to complete it or **Request correction** to send it back.
13. Approvers review the submitted entity data, approve it, or reopen data collection for corrections.
14. Module users use **Analytics & Reporting** to analyze and export the result.

## System Behavior

- The report list is empty until a report is created; the empty state offers **Create report**.
- A newly created report opens from the **Manage** button on the report card.
- For entity-based reports, the Data collection page shows setup guidance until a workflow exists.
- The setup wizard creates a workflow that links the report, selected entities, due date, and initial entity status.
- Starting the report sends workflow notifications to assigned entity managers.
- Assessment question pages can create explicit **Request data** requests. These are separate from workflow-start notifications and appear in the global Requests area.
- Data provider users land in the global **Requests** area and can answer their own received requests, but they do not see **Modules**, **Reporting structure**, or **Users** unless another role grants that access.
- A selected previous report is not used to pre-fill the new report. It is used later by Analytics & Reporting to compare current-year Taxonomy table values with previous-year taxonomy-aligned proportions for matching activities.

## Data Model

- Report metadata: title, year, collection mode, creator, and optional previous report reference.
- Workflow metadata: selected entity IDs, due date, status, workflow entity statuses, and generated entity report IDs.
- Entity data: EU Taxonomy positions assigned in Reporting structure.
- Assessment data: selected activities, minimum safeguard answers, alignment answers, financial values, and step status.
- Requests: individual data requests sent from a question or datapoint, with requester, receiver, module, report context, due date, and status.

## States And Statuses

- Before setup: Data collection is not started.
- After setup but before start: workflow status is **Draft**.
- After clicking **Start report**: workflow and selected entities move to **In progress**.
- Entity-level steps progress independently through not started, in progress, and complete states.
- Entity workflow status can move to approval/review and then completed, or back to in progress when corrections are requested.

## Validation And Error Handling

- Report creation stays disabled until title, year, and data collection mode are provided.
- Entity selection cannot proceed with no selected entity.
- Due date selection cannot proceed until a valid future date is selected in the date picker.
- The final setup step includes a checklist before **Finish set up**.
- **Request data** requires at least one receiver before **Send** is enabled.
- The **To** picker is populated by eligible users for the entity. Add request-only users under **Data providers** on the entity if they are missing from the picker.

## Imports, Exports, And Integrations

- Accounting standards support financial data classification and are accessed from the EU Taxonomy left navigation.
- Financial data can be entered at activity level and supports simple or detailed modes.
- The analytics area uses collected eligibility, alignment, and financial information to produce the Taxonomy table and dashboards. When a previous report is linked, it can also show previous-year alignment proportion values for matching activities.

## Notifications

- Starting a data collection workflow notifies assigned entity managers.
- Sending **Request data** creates an outgoing request and notifies the receiver.
- Request status changes are visible in the global Requests area: **Pending** after send, **Review** after the receiver submits, and **Completed** after the sender accepts the answer.
- Live validation found some workflow toast copy still using legacy terminology; documentation should describe these users as entity managers.

## Edge Cases

- If users choose parent-company-only data entry, the entity selection setup is skipped and the assessment pages open directly.
- If no entities exist in Reporting structure, users must create them before setting up entity data collection.
- Selecting a previous report does not copy activities, financial values, answers, workflow setup, selected entities, or requests into the new report.
- The empty EU Taxonomy Launchpad currently displays ESRS wording in the live UI; this should be treated as a UI copy issue, not as product behavior.
- Global Requests can remain empty after starting a workflow, because workflow-start notifications are not the same as explicit data requests.

## Source Evidence

- [How to get started with the EU Taxonomy module](../99-source-freshdesk/content/how-to-get-started/eu-taxonomy/103000304370-how-to-get-started-with-the-eu-taxonomy-module.md)

## Code Exploration Checklist

- Frontend routes, screens, permission gates, and live UI flow validated.
- Backend report creation, workflow setup, workflow start, and step-status behavior reviewed.
- Request creation and global Requests behavior validated in the live UI.

## Imported Freshdesk Content

### How to get started with the EU Taxonomy module

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000304370-how-to-get-started-with-the-eu-taxonomy-module](https://daato.freshdesk.com/en/support/solutions/articles/103000304370-how-to-get-started-with-the-eu-taxonomy-module)

With Daato, we have developed an intuitive workflow to support you in calculating taxonomy eligibility and aligment. You benefit from:

- Efficient data collection options
- Simplified way to determine taxonomy eligibility
- User-friendly questions to determine taxonomy alignment
- Overview of the results and report export of the taxonomy table

In this article, we will show you how to start working with the taxonomy module on Daato and get your first taxonomy report.

Before you get started, take another look at the roles in the taxonomy module here.

**Background EU Taxonomy**

The EU Taxonomy Regulation provides a framework for the standardised classification of sustainable economic activities. It centres on six environmental objectives:

- Climate protection
- Adaptation to climate change
- Sustainable use and protection of water and marine resources
- Transition to a circular economy
- Prevention and control of pollution
- Conservation and restoration of biodiversity and ecosystems

For an economic activity to be considered sustainable under the EU Taxonomy Regulation, it must contribute to at least one of these environmental objectives while ensuring that it does not negatively impact any of the other objectives. For example, an activity that contributes to climate protection but damages biodiversity cannot be considered sustainable.

The assessment of the sustainability of an economic activity is based on the following criteria, which relate to the stated environmental objectives:

- The economic activity of the company is recognised as eligible under the EU taxonomy.
- The activity fulfils basic safety standards, such as the UN Guiding Principles on Business and Human Rights, in order to avoid negative social impacts.
- The activity contributes significantly to at least one of the environmental objectives.
- The activity does not significantly harm any of the environmental objectives (Do No Significant Harm, DNSH).

These criteria ensure that sustainable economic activities are not only environmentally beneficial, but also have no negative impact on other environmental objectives.

**Launchpad**

In the Launchpsd, as in each of the Daato modules, we present the most important steps on the way to your taxonomy report. Here you can see the launchpad:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-001.png)

> Video: [HeyGen video player](https://app.heygen.com/embeds/d02bf85da9904604ad88f51d8a1692b9)

**Create entities**

If you want to collect data from several entities as part of your taxonomy report or include them in your group taxonomy calculation, you must create them in the [organisational structure](../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md) and assign managers and approvers to them.

**Create a new report**

The first step in the module is to create a taxonomy report. This is done in the Reporting menu item. Click on the ‘New report’ button to create your first taxonomy report.

In this step you also have to make the first important decision: do you want to record data from subsidiaries or do you have all the information available at group level? Here is an explanation:

- If, for example, you have no subsidiaries, or all financial data (sales, capex, opex) including that of possible subsidiaries is available at group level and there is also sufficient knowledge here about the business activities of all companies, you can decide against collecting data from subsidiaries.
- If you have subsidiaries whose financial data you do not have directly, or subsidiaries with business activities that are very different from yours and for which you do not have detailed information, you should include subsidiaries.

![Image](../99-source-freshdesk/assets/articles/103000304370/image-002.png)

> Video: [HeyGen video player](https://app.heygen.com/embeds/fbb1195d381c481e8caf993409d8531e)

**EU taxonomy assessment without subsidiaries**

Once you open your first taxonomy report, you will see a step-by-step process that guides you through the different requirements on the way to the taxonomy report. These are as follows:

Taxonomy Elibility

Having assessed the minimum protection standards, the next step is to assess the taxonomy eligibility of your organisation. In this regard, the Taxonomy Regulation outlines various business activities that potentially contribute to one (or more) of the environmental criteria. Here you should check which economic activities you fulfil as a company or in which you are active, or in which of the areas you record CAPEX or OPEX expenditure.

If your company produces cement, for example, the category ‘Production of cement’ would be relevant, particularly with regard to turnover. If, on the other hand, you operate photovoltaic systems and generate electricity, for example, this would be relevant for your company.

Please note that you as a company or in your group can also have several sub-activities in one taxonomy activity. You can use the activity's description function for this. For example, if you produce different types of cement, it is possible that one of the products fulfils the technical screening criteria with regard to the substantial contribution to an environmental goal and the DNSH criteria, while another product from your product portfolio does not. In this case, you should create two sub-activities in the taxonomy activity ‘Production of cement’, e.g. labelled as ‘Climate-neutral cement’ and ‘Common cement’.

This breakdown will allow you to answer the questions on the substantial contribution and the DNSH criteria for both sub-activities and help Daato to understand which activities in your portfolio are taxonomy-eligible and which are taxonomy-compliant.

![Image](../99-source-freshdesk/assets/articles/103000304370/image-003.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-004.png)

Minimum social standards

The so-called minimum safeguards under Article 18 of the EU Taxonomy Regulation (EU) 2020/852 are intended to ensure that an economic activity can only be considered ‘sustainable’ (taxonomy-compliant) if it also complies with international human rights standards and regulations on issues such as bribery and corruption, taxation and fair competition.

Daato has translated the relevant criteria from the Taxonomy Regulation into user-friendly and easy-to-understand questions that you can answer. We also recommend uploading possible documents, e.g. for audit purposes, to be able to substantiate your answers.

With Daato, you answer the questions per activity. If you fulfil the standards, you can continue the process with the taxonomy capability assessment for the respective activity. If you do not meet the standards, you have no chance of taxonomy compliance.

> Video: [HeyGen video player](https://app.heygen.com/embeds/55f1278ca06045bf89e320e169ada661)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-005.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-006.png)

Taxonomy alignment

Following the assessment of taxonomy capability and the creation of your economic activities, the next question is whether the technical screening criteria have been met. There are two key questions here:

- Does the activity make a substantial contribution to one of the six environmental objectives?
- Does your activity not have a negative impact on the other five environmental objectives (DNSH criteria)?

Both questions can be assessed using several complex criteria derived from the Taxonomy Regulation and its delegated acts. Daato has formulated these criteria in the form of user-friendly questions, allowing you to assess both aspects in a simplified way. Meanwhile, you can constantly see how your answers affect your taxonomy compliance assessment - for example, whether they are still aligned or no longer aligned due to a particular answer. You can also upload documents at any time, e.g. as receipts, and forward the questions to [colleagues](../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080945-how-to-request-data.md).

> Video: [HeyGen video player](https://app.heygen.com/embeds/b1e9a20ad726447a99ac2cde1abbc0c3)

Overview of taxonomy-aligned activities:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-007.png)

Answering the criteria for the respective activity:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-008.png)

Add financial data

Last but not least is the addition of financial data, which is necessary for Daato to calculate your specific taxonomy eligibility and compliance. This works as follows:

You specify the total turnover, CAPEX and OPEX of your company

1. In order to calculate how much of your turnover, CAPEX and OPEX is taxonomy-eligible and taxonomy-compliant, we need the total values. You can simply enter these in the corresponding windows.
2. You assign the corresponding turnover, CAPEX and OPEX to your activities (and any sub-activities)

Now you need to assign the partial turnover, CAPEX and OPEX to your activities and sub-activities, as this is the only way Daato can calculate the percentage of taxonomy eligibility and compliance. There are two ways to do this in the system:

1. Simple: you enter the overarching figures per activity, i.e. the turnover, CAPEX and OPEX per activity or sub-activity.


   > Video: [HeyGen video player](https://app.heygen.com/embeds/b1e9a20ad726447a99ac2cde1abbc0c3)
2. Advanced: You upload all financial accounting postings from the areas of turnover, CAPEX and OPEX and then assign them to the respective activities or sub-activities. This allows you to document the postings directly in the tool, which can be helpful for auditors. To simplify this process, you can also upload a booking standard. There is a separate menu in the module for this. There you can assign certain accounts to the sales, CAPEX or OPEX criterion and thus ensure that the postings are assigned to the correct categories when uploaded to Daato.


   > Video: [HeyGen video player](https://app.heygen.com/embeds/8bab18fb38954c57ab980973e57e61b1)
3. Daato calculates taxonomy eligibility and alignment

As soon as you have added the financial data for your entire company, as well as the activities and sub-activities, Daato will automatically calculate your taxonomy eligibility and compliance in the background.

![Image](../99-source-freshdesk/assets/articles/103000304370/image-009.png)

Analysis & report

In the final step, you now have two options for viewing the results of your report:

- An analysis dashboard with all the relevant figures.
- The taxonomy table, which must be published.

> Video: [HeyGen video player](https://app.heygen.com/embeds/86669eab834f4371b776c2450c3c11ca)

You can then download the taxonomy table by clicking on ‘Export report’.

![Image](../99-source-freshdesk/assets/articles/103000304370/image-010.png)

**EU taxonomy assessment with subsidiaries**

The taxonomy assessment process involving subsidiaries is very similar to the process described above, but several of the steps mentioned are not only carried out once at group level, but also by the subsidiaries. This applies in particular to the steps for taxonomy capability and conformity as well as the addition of financial data. The minimum protection standards are answered at group level.

The module draws on the organisational structure in which you, as the user, can store managers responsible for all entities (and, if desired, those authorised to approve) for the taxonomy module. If you select the data entry of entities or subsidiaries in the taxonomy module at the beginning, they will then receive requests after completing the step on the minimum protection standards in order to complete the following steps themselves:

- Taxonomy capability
- Taxonomy compliance
- Add financial data

The data entries of the subsidiaries are then aggregated so that you automatically have an overall overview of your taxonomy eligibility and compliance at group level.

> Video: [HeyGen video player](https://app.heygen.com/embeds/e5fb6973402f41c996c2ff50b7291283)

Structure of the step sequence at group level:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-011.png)

Setup of data collection, including deadline and selection of entities:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-012.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-013.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-014.png)

Overview and start of data collection:

![Image](../99-source-freshdesk/assets/articles/103000304370/image-015.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-016.png)

![Image](../99-source-freshdesk/assets/articles/103000304370/image-017.png)

The subsidiaries will then see the workflow described above for the parent company level to determine taxonomy-eligible activities, assess compliance, add financial data and **send their data back to you**.

![Image](../99-source-freshdesk/assets/articles/103000304370/image-018.png)
