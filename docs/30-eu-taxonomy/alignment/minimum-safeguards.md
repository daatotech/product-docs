---
title: "Minimum Safeguards"
module: "EU Taxonomy"
flow: "Alignment"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/minimum-safeguards/103000306857-minimum-safeguards-what-they-are-and-how-to-handle-them.md"
---

# Minimum Safeguards

## Purpose

Minimum Safeguards is the EU Taxonomy step where users answer social-safeguard questions for each selected taxonomy activity. The answers influence whether the activity can continue toward taxonomy alignment.

## User Roles And Permissions

- Entity managers answer Minimum Safeguards questions for assigned entities while the workflow is in progress.
- Module managers can work on report contexts they manage.
- Approvers review the answers during the entity or report approval process.
- Data providers can answer safeguard requests sent to them, but they do so from **Requests** and do not need EU Taxonomy module access.

## Entry Points

- Open **EU Taxonomy** from **Modules**.
- Open a report/entity from **Reports**.
- Select **Minimum safeguards** from the EU Taxonomy step navigation.
- Click **Assess** on the relevant activity card.

## Main User Flow

1. Select at least one activity in Eligibility.
2. Open **Minimum safeguards**.
3. Click **Assess** on the activity.
4. Answer the Yes/No safeguard questions.
5. Use **Request data** on a question if another user should provide the answer.
6. In the request drawer, choose an eligible receiver in **To**, set the due date, optionally add a message, and click **Send**.
7. The receiver opens the request from **Requests** -> **Received**, answers the question, and submits it.
8. The sender reviews the submitted answer from **Requests** -> **Sent** and clicks **Accept the answer** or **Request correction**.
9. Return to the Minimum safeguards overview to see the activity result.
10. Complete the step once all required questions are answered.

## System Behavior

- The Minimum safeguards overview lists selected activities and shows each activity's result.
- Each activity assessment page shows a calculated assessment result, question blocks, **Activity**, **Details**, and **Request data** actions.
- Sending **Request data** opens the standard request drawer with request name, receiver, due date, and message.
- The request name includes the activity description and the specific question.
- The receiver picker is populated from the entity's eligible users. Request-only receivers must be added under **Reporting structure** -> entity details -> **Data providers** before they appear.

## Data Model

- Minimum safeguard answers are stored for the report/entity/activity context.
- Each answer is tied to a question and contributes to the calculated assessment result.
- Data requests are linked back to the report, entity, activity, page, and data point.

## States And Statuses

- The step starts as not started or in progress.
- Each activity can show a pending or calculated result depending on answered questions.
- The step can become complete only after required safeguards information is provided.

## Validation And Error Handling

- **Complete step** remains disabled while required answers are missing.
- **Request data** requires a receiver and due date before it can be sent.
- Users can answer questions directly or use requests when the answer owner is elsewhere.
- Submitted request answers are read-only for the receiver while the request is in **Review**.

## Imports, Exports, And Integrations

- Minimum safeguards answers are used by alignment and final Taxonomy reporting.
- Requests created from safeguard questions appear in the global **Requests** area under **Sent**, **Received**, or **All** depending on the user's relationship to the request.

## Notifications

- Sending a data request notifies the receiver and creates a pending request.
- Request answers or corrections update request status and can notify the sender. The observed lifecycle is **Pending** after send, **Review** after receiver submission, and **Completed** after sender acceptance.

## Edge Cases

- The entity cannot complete the Minimum safeguards step if required questions are unanswered.
- If an activity has no valid path to alignment because safeguards fail, downstream alignment results reflect that.
- The global Requests tab is populated by explicit question-level requests, not by simply opening the Minimum safeguards page.

## Source Evidence

- [Minimum safeguards - what they are and how to handle them?](../../99-source-freshdesk/content/eu-taxonomy/minimum-safeguards/103000306857-minimum-safeguards-what-they-are-and-how-to-handle-them.md)

## Code Exploration Checklist

- Minimum safeguards activity assessment page validated in live UI.
- Request data action validated on safeguard questions.
- Step completion and required-answer behavior reviewed.

## Imported Freshdesk Content

### Minimum safeguards - what they are and how to handle them?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000306857-minimum-safeguards-what-they-are-and-how-to-handle-them-](https://daato.freshdesk.com/en/support/solutions/articles/103000306857-minimum-safeguards-what-they-are-and-how-to-handle-them-)

**Minimum Safeguards – What Are They?**

> Video: [HeyGen video player](https://app.heygen.com/embeds/55f1278ca06045bf89e320e169ada661)

The approach to (social) minimum safeguards appears in various recent EU regulations and addresses the negative impacts of economic activities. According to Article 18 of the EU Taxonomy Regulation (EU) 2020/852, the so-called minimum safeguards aim to ensure that an economic activity can only be considered "sustainable" (taxonomy-aligned) if it complies with international human rights standards and regulations on issues such as bribery and corruption, taxation, and fair competition. These standards are intended to help shape future economic activities to be not only climate-friendly but also compliant with human rights and fair practices.

The underlying guidelines mentioned in Article 18, which serve as the basis for the minimum safeguards, target a wide range of audiences, from governments to multinational companies and other organizations. Article 18 outlines the following key frameworks:

- OECD Guidelines for Multinational Enterprises,
- United Nations Guiding Principles on Business and Human Rights,
- Fundamental principles and rights from the eight core conventions of the International Labour Organization (ILO), and
- The International Bill of Human Rights.

**How Do You Address This in Daato?**

Daato has translated the relevant criteria from the Taxonomy Regulation into user-friendly and easy-to-understand questions that you can answer. We also recommend uploading any supporting documents, such as for audit purposes, to provide evidence for your responses.

In Daato, you answer these questions for each taxonomy activity. If you meet the standards, you can proceed with the taxonomy eligibility assessment. If you do not meet the standards, there is no opportunity to achieve taxonomy alignment.

![Image](../../99-source-freshdesk/assets/articles/103000306857/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000306857/image-002.png)
