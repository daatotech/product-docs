---
title: "Answering Data Requests"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080946-how-to-answer-a-data-request-you-just-received.md"
---

# Answering Requests

## Purpose

Answering a request lets the recipient provide the requested data, comments, files, or plan details and send the answer back for review.

## Who Can Use It

The assigned request recipient can answer an incoming request while it is pending. Some planned request types also allow the recipient to move from planned to review.

## Where To Find It

Recipients can open a request from an email link, from the request landing page, or from the **Requests** button in the top global navigation. Incoming requests are shown under the **Received** tab.

## How It Works

The request page loads the request and the relevant report page. The recipient fills in the requested fields. When they submit, the frontend checks required fields and shows validation errors if required answers are missing.

For normal requests, submitting changes the status from pending to review. For collaboration requests, submitting can complete the request and merge the collaborated data points back into the base report. For remedial-action and preventive-measures request types, the page can show a planning flow and save a planned status with a deadline.

## Cases And Rules

- Only incoming pending requests show the normal answer-and-submit flow.
- Required missing values block submission and show errors.
- Pending requests can be submitted to review.
- Planned requests can be submitted to review.
- Pending SCDD remedial or preventive request types can be moved to planned with a deadline.
- Completed, rejected, canceled, or outdated requests are read-only for normal answering.
- If the user tries to leave with unsent changes, the page can show a confirmation modal.
- Some request types show special embedded forms, for example code of conduct, self-assessment, double materiality survey, or decarbonization flows.

## Information Saved

Answers are saved on the request report first. When the answer is accepted or collaboration is completed, the relevant values are merged into the base report.

## Notifications And Side Effects

Submitting an answer to review triggers a request answered event. The creator can receive an email unless the related notification is disabled.

## Implementation References

- Request page: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Request custom block rendering: `apps/frontend/src/components/RequestCustomBlock.tsx`
- Questionnaire blocks and inputs: `apps/frontend/src/components/Blocks/Questionnaire/*`, `apps/frontend/src/components/inputs/*`
- Status update endpoint: `apps/api/src/app/request/request.controller.ts`
- Status update handler and allowed transitions: `apps/api/src/app/request/commands/handlers/update-status.handler.ts`
- Report data merge helpers: `apps/api/src/app/reports/report.repository.ts`, `apps/api/src/app/request/commands/handlers/accept-request.handler.ts`

## Source Evidence

- [How to answer a data request you just received?](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080946-how-to-answer-a-data-request-you-just-received.md)

## Imported Freshdesk Content

### How to answer a data request you just received?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000080946-how-to-answer-a-data-request-you-just-received-](https://daato.freshdesk.com/en/support/solutions/articles/103000080946-how-to-answer-a-data-request-you-just-received-)

Anyone receiving a data request will receive an email notification with a button to follow and fulfill the request, here is an example:

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-001.png)

Once you are passed the log-in portal, you will directly land on your received requests. Click on the one you would like to submit.

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-002.png)

On the request page, you can see all its details and the actual data to provide.

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-003.png)

Fill out each data point requested and, once you are done, click on “Submit” in the top right corner.

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-004.png)

You can leave a comment, this is a great opportunity to express concerns or give context to the request and the answer you just gave.

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-005.png)

Once you click ‘submit’, a confirmation message will appear and the person who requested the data from you will be notified of your activity. The request status is now in “Review”.

![Image](../../99-source-freshdesk/assets/articles/103000080946/image-006.png)
