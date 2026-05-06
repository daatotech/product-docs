---
title: "Selecting Activities"
module: "EU Taxonomy"
flow: "Eligibility"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000312650-selecting-the-right-activities.md"
---

# Selecting Activities

## Purpose

This page explains how users select EU Taxonomy activities from the Add activity drawer and how those selected activities drive the rest of the EU Taxonomy assessment.

## User Roles And Permissions

- Entity managers select activities for assigned entities while data collection is in progress.
- Module managers and admins can select activities for report contexts they manage.
- Approvers can review selected activities but do not normally perform data entry.

## Entry Points

- Open the relevant report/entity in **EU Taxonomy**.
- Select the **Eligibility** step.
- Click **Add activity**.

## Main User Flow

1. Click **Add activity** from the Eligibility page.
2. Review the activity categories and counts.
3. Expand a category, for example **Energy**.
4. Use the category search field if needed.
5. Select the checkbox next to each relevant taxonomy activity.
6. Click **Confirm**.
7. Add or adjust the activity description in the Eligibility table.

## System Behavior

- The drawer groups activities by EU classification category.
- Each activity row shows EU classification, environmental topic, and taxonomy code.
- The category count updates as activities are selected.
- Confirming selection adds the chosen activity rows to the Eligibility table and makes them available in downstream assessment steps.

## Data Model

- Activity selection stores the taxonomy code, EU classification, environmental topic, company description, report ID, and optional entity ID.
- A selected activity can appear for more than one environmental topic when applicable.

## States And Statuses

- Unselected activities remain available in the drawer.
- Selected activities are displayed in the Eligibility table.
- Downstream steps remain pending until required answers and financial information are completed.

## Validation And Error Handling

- The drawer **Confirm** button is disabled until at least one activity is selected.
- The Eligibility **Complete step** button remains disabled until required eligibility conditions are met.
- If users choose the wrong activity, they can use the activity row actions to remove it and add the correct one.

## Imports, Exports, And Integrations

- Selected activities are used in minimum safeguards, alignment assessment, financial information, analytics, and export.
- Activity guidance links are shown from the Eligibility page and assessment pages.

## Notifications

- Selecting activities does not send notifications.
- Requests are only sent when the user clicks **Request data** on a question or datapoint.

## Edge Cases

- Some activity names can appear more than once because they are assessed under different environmental topics.
- Users should describe the company-specific activity clearly because that description is reused in later steps and requests.

## Source Evidence

- [Selecting the right activities](../../99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000312650-selecting-the-right-activities.md)

## Code Exploration Checklist

- Add activity drawer validated in live UI.
- Activity category, environmental topic, and taxonomy code behavior reviewed.
- Downstream use of selected activities documented.

## Imported Freshdesk Content

### Selecting the right activities

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312650-selecting-the-right-activities](https://daato.freshdesk.com/en/support/solutions/articles/103000312650-selecting-the-right-activities)

The Taxonomy Regulation lists various business activities that have the potential to contribute to one (or more) of the six environmental objectives. You should assess which economic activities your company fulfills or is involved in, or in which areas you have CAPEX or OPEX expenditures.

For example, if your company produces cement, the category "Manufacture of cement" would be particularly relevant in terms of revenue. If, on the other hand, you operate photovoltaic systems and generate electricity, this would be relevant for your company. If no taxonomy activities match your business activities, the assessment is complete, and you do not have the possibility to achieve taxonomy alignment.

**How does it work on Daato?**

Daato presents the taxonomy activities in the software as a list and enables you to select the activities relevant to your company.

![Image](../../99-source-freshdesk/assets/articles/103000312650/image-001.png)

**What should be considered?**

It is important to note that each activity can contribute to only one (!) of the six environmental objectives of the taxonomy. Most activities are only listed under one environmental objective, but some activities appear multiple times in the list (see the following screenshots). The information icon will indicate which environmental objective the activity contributes to. This will later affect the questions in the context of the taxonomy alignment assessment.

For example, the activity "Renovation of existing buildings" can contribute to the environmental objective "Climate Change Mitigation" (CCM 7.2) as well as the objective "Contribution to the Circular Economy" (CE 3.2). You will ultimately need to decide which of the activities (potentially both) is relevant for you. For this, you can use the Excel list at the end of this article, which describes the activities in more detail. An explanation follows after the screenshots.

![Image](../../99-source-freshdesk/assets/articles/103000312650/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000312650/image-003.png)

**Are you unsure which activities are relevant for you?**

You can decide which of your business activities are taxonomy-eligible with the help of the Excel document attached to this article. In it, you will find:

- A tab for each environmental objective

- Names of the activities (as well as sectors, etc.)

- Descriptions of the activities

Based on these criteria, you can decide which activities are relevant and to which environmental objective they contribute.

![Image](../../99-source-freshdesk/assets/articles/103000312650/image-004.png)


  Attachments (1)


    [xlsx Taxonomy_Activitites_Daato.xlsx 267 KB](https://daato.freshdesk.com/helpdesk/attachments/103147267992)
