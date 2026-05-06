---
title: "Alignment Assessment"
module: "EU Taxonomy"
flow: "Alignment"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/alignment-assessment/103000306885-alignment-assessment.md"
---

# Alignment Assessment

## Purpose

Alignment Assessment determines whether selected taxonomy activities meet the required substantial contribution and Do No Significant Harm criteria for the relevant environmental topic.

## User Roles And Permissions

- Entity managers can complete alignment assessments for assigned entities.
- Module managers can work on report contexts they manage.
- Entity approvers and module approvers can review alignment answers and request corrections where permitted.
- Data providers can answer alignment requests sent to them from **Requests**, without receiving EU Taxonomy module access.

## Entry Points

- Open **EU Taxonomy** from **Modules**.
- Open the relevant report/entity from **Reports**.
- Select **Alignment** from the EU Taxonomy step navigation.
- Click **Assess** on the activity that needs alignment assessment.

## Main User Flow

1. Complete or progress Eligibility and Minimum safeguards for the activity.
2. Open **Alignment**.
3. Select the activity and click **Assess**.
4. Answer the alignment questions for substantial contribution and DNSH criteria.
5. Use **Request data** on a question if input is needed from another user.
6. Choose a receiver in **To**, set a due date, optionally add a message, and click **Send**.
7. The receiver answers from **Requests** -> **Received** and submits the answer for review.
8. The sender accepts the answer or requests a correction from **Requests** -> **Sent**.
9. Review the calculated alignment result.
10. Complete the alignment step once required information is provided.

## System Behavior

- Alignment pages are activity-specific and topic-specific.
- The product calculates the result from the user's answers.
- Question blocks expose **Activity**, **Details**, and **Request data** actions.
- Request-only receivers appear in the **To** picker only after they are added to the entity under **Reporting structure** -> **Data providers**.
- Alignment status contributes to analytics and report output.

## Data Model

- Alignment answers are stored by report/entity/activity/environmental topic/question.
- Calculated status is derived from those answers and the taxonomy criteria.
- Requests created from alignment questions store the module, report, entity, page, activity, and datapoint context.

## States And Statuses

- Activities start with pending or in-progress alignment results.
- Alignment can be complete when all required questions for the activity are answered.
- Entity submit remains unavailable until required alignment, safeguards, eligibility, and financial information are complete.

## Validation And Error Handling

- **Complete step** remains disabled until required alignment answers are provided.
- Requests cannot be sent without a receiver and due date.
- If a prerequisite step is incomplete, later submission remains blocked.
- Accepted request answers are included in the report. If the sender requests a correction, the request is sent back instead of completed.

## Imports, Exports, And Integrations

- Alignment results feed analytics, dashboards, the Taxonomy table, and export.
- Request data actions integrate with the global Requests area.

## Notifications

- Sending request data notifies the receiver.
- Review, correction, and acceptance actions update request status and can trigger notifications. The request appears as **Pending** after send, **Review** after receiver submission, and **Completed** after sender acceptance.

## Edge Cases

- An activity can be eligible but not aligned if alignment criteria are not met.
- If Minimum safeguards fail, alignment cannot produce a positive taxonomy-aligned result.
- The same activity can require different answers for different environmental topics.

## Source Evidence

- [Alignment assessment](../../99-source-freshdesk/content/eu-taxonomy/alignment-assessment/103000306885-alignment-assessment.md)

## Code Exploration Checklist

- Alignment step and activity-specific assessment behavior reviewed.
- Request data behavior aligned with the global Requests flow.
- Downstream analytics/export dependencies documented.

## Imported Freshdesk Content

### Alignment assessment

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000306885-alignment-assessment](https://daato.freshdesk.com/en/support/solutions/articles/103000306885-alignment-assessment)

Once you have identified which taxonomy activities are covered by your company, the next major challenge in the EU taxonomy assessment is the question of taxonomy alignment. This involves determining whether you meet the technical screening criteria set by the Taxonomy Regulation. Two key questions arise:

- Do your activities make a **substantial contribution** to one of the six environmental objectives?
- Do your activities avoid **negatively affecting the other five environmental objectives** (DNSH criteria)?

Both questions can be evaluated through several complex criteria derived from the Taxonomy Regulation and its delegated acts. For example, an automotive company would need to confirm that the emissions-free cars it produces truly do not emit any emissions. Similarly, the cement manufacturer from the previous example would need to prove that their climate-neutral cement stays below a specified CO2 emission threshold per ton.

Daato has formulated the technical screening criteria as user-friendly questions, providing decision trees to simplify the evaluation of both aspects. Throughout the process, you can constantly monitor how your answers affect your taxonomy alignment assessment — for instance, whether you remain aligned or become non-aligned due to a specific response. Additionally, you can upload supporting documents at any time and forward the questions to colleagues if needed.

Overview of Taxonomy-Eligible Activities:

![Image](../../99-source-freshdesk/assets/articles/103000306885/image-001.png)

Answering the Criteria for Each Activity:

![Image](../../99-source-freshdesk/assets/articles/103000306885/image-002.png)

Please note that some questions come with conditionalities and are based on the answers to previous questions. As a result, not all questions are displayed from the start.

If an answer does not meet the alignment criteria, a warning message will be displayed. You can still proceed with the questionnaire, but only for informational purposes.

> Video: [HeyGen video player](https://app.heygen.com/embeds/b1e9a20ad726447a99ac2cde1abbc0c3)
