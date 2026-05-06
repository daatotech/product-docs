---
title: "Eligibility Assessment"
module: "EU Taxonomy"
flow: "Eligibility"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000306883-eligibility-assessment.md"
---

# Eligibility Assessment

## Purpose

Eligibility Assessment is the EU Taxonomy step where users select the taxonomy activities that are relevant to the company or selected entity. Those activities become the basis for minimum safeguards, alignment, financial information, analytics, and export.

## User Roles And Permissions

- Module managers and admins can assess eligibility for report contexts they manage.
- Entity managers can assess eligibility for assigned entities while the workflow is in progress.
- Approvers can review eligibility information where their role allows entity or group-level review.

## Entry Points

- Open **Modules** -> **EU Taxonomy**.
- Open **Reports**, choose a report, and open the relevant entity from the Data collection hierarchy or the parent-company-only report.
- Select the **Eligibility** step in the entity/report step navigation.

## Main User Flow

1. Open the **Eligibility** step.
2. Click **Add activity**.
3. Expand the relevant activity category, such as **Energy**.
4. Select one or more taxonomy activities from the table.
5. Confirm the selection.
6. Add a company-specific description for the selected activity.
7. Continue to Minimum safeguards and Alignment for the selected activity.
8. If a question needs input from someone else, use the **Request data** button on the assessment question page.

## System Behavior

- The Add activity drawer lists EU Taxonomy activity categories and activity counts.
- Selecting an activity creates activity records for the report/entity and environmental topic.
- The selected activities appear in the Eligibility table with taxonomy code, EU classification, and company description.
- Once activities exist, the no-activity completion option is disabled.

## Data Model

- Eligibility data is tied to the report ID, optional entity ID, taxonomy activity, environmental topic, taxonomy code, and company description.
- Selected activities are reused by minimum safeguards, alignment, and financial information steps.
- Step status is stored separately from the activity records.

## States And Statuses

- Eligibility starts as **notStarted**.
- It moves to **inProgress** when activities or answers are added.
- It becomes **complete** when the eligibility step is completed or when the no-activities path is valid and completed.

## Validation And Error Handling

- Activity selection requires confirming at least one selected activity.
- Company descriptions can be edited directly in the activity table.
- **Complete step** stays disabled while required eligibility information is incomplete.

## Imports, Exports, And Integrations

- Selected activities feed the downstream minimum safeguards, alignment, financial information, analytics, and export output.
- Guidance links open Freshdesk articles from the Eligibility step.

## Notifications

- Eligibility itself does not send workflow notifications.
- Data-point-level **Request data** actions create request notifications and outgoing request records.

## Edge Cases

- If the entity has no relevant taxonomy activities, the user can complete the step with no activities before adding any activity.
- After at least one activity is added, the no-activities option is disabled.
- The Add activity drawer can show the same taxonomy activity for different environmental topics.

## Source Evidence

- [Eligibility assessment](../../99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000306883-eligibility-assessment.md)

## Code Exploration Checklist

- Eligibility route and activity selection UI validated.
- Activity selection behavior reviewed in frontend EU Taxonomy components.
- Request data action validated on assessment question pages.

## Imported Freshdesk Content

### Eligibility assessment

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000306883-eligibility-assessment](https://daato.freshdesk.com/en/support/solutions/articles/103000306883-eligibility-assessment)

The Taxonomy Regulation lists various business activities that can potentially contribute to one (or more) of the six environmental objectives. You should assess which economic activities your company engages in or operates within, or in which areas you have CAPEX or OPEX expenditures.

For example, if your company produces cement, the category "Cement Production" would be particularly relevant in terms of revenue. On the other hand, if you operate photovoltaic systems and generate electricity, this would be relevant for your company. If no taxonomy activities match your business operations, the evaluation is complete, and you do not have the opportunity to achieve taxonomy alignment.

Please note that your company can also record multiple sub-activities under one taxonomy activity. For example, if you produce different types of cement, one of your products may meet the Technical Screening Criteria regarding a substantial contribution to an environmental objective and the DNSH (Do No Significant Harm) criteria, while another product in your portfolio may not. In this case, you should create two sub-activities under the taxonomy activity "Cement Production," labeled, for instance, "Climate-Neutral Cement" and "Regular Cement."

*Daato presents the taxonomy activities in the software as a list, allowing you to select them and add relevant sub-activities. Various examples are provided to help guide the selection of activities. Additionally, you can involve your subsidiaries or other entities, if necessary, allowing them to carry out this assessment for their respective business areas.*

![Image](../../99-source-freshdesk/assets/articles/103000306883/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000306883/image-002.png)
