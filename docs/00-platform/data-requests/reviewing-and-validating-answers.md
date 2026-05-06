---
title: "Reviewing And Validating Answers"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000087089-how-to-review-data-request-answers-from-a-data-provider.md"
---

# Reviewing And Validating Answers

## Purpose

Reviewing lets the request creator or an authorized manager decide whether submitted answers should be accepted, sent back for changes, rejected, or cancelled.

## Who Can Use It

The request creator can review their outgoing requests. Admins, module managers, and relevant entity managers can also review in cases allowed by the request access rules. The recipient cannot accept their own answer as an admin-style reviewer.

## Where To Find It

Open the **Requests** button in the top global navigation, then use the **Sent** tab or **All** tab to find requests waiting for review. Review actions appear on the request detail page when the request is in **Review** status and the user has permission to review it.

## How It Works

When a request is in review, the reviewer can accept the answer. Accepting merges the answered values into the original report, marks the request completed, and records the acceptance date.

The reviewer can also request changes. This adds a message, moves the request back to pending, and notifies the contributor. The contributor can then update and resubmit.

If more than one matching open request exists for the same base report, page, and data points, accepting one answer opens a choice: cancel the other open matching requests or keep them open.

## Cases And Rules

- Accept is allowed only when the request status is review.
- Accept is allowed for the creator, authorized module manager, authorized entity manager, or an admin who is not the recipient.
- Request changes are allowed for the creator or authorized manager while the request is in review, and also for collaboration requests.
- Reject is allowed for the creator or contributor if the request is not canceled.
- The frontend shows cancel actions only in the request contexts where cancellation is allowed to the user. The backend blocks requests that are already canceled.
- Accepting decarbonization requests and ESRS double materiality survey requests can trigger module-specific accept behavior.
- Collaboration request acceptance handles only the collaborated data points.
- Requesting changes on an external paired request also propagates to the external request when one exists.

## Information Saved

Review actions update the request status and dates, append review messages, log status events, and update report data when answers are accepted.

## Notifications And Side Effects

Accepting, requesting changes, rejecting, and cancelling emit status events. Request changes, rejections, and cancellations can trigger emails based on recipient settings.

## Implementation References

- Frontend review actions: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Request details and message drawer: `apps/frontend/src/components/RequestDetails.tsx`, `apps/frontend/src/components/Drawer/customDrawers/MessagesDrawer.tsx`
- Access rules: `apps/api/src/app/request/helpers.ts`
- Accept endpoint/handler: `apps/api/src/app/request/request.controller.ts`, `apps/api/src/app/request/commands/handlers/accept-request.handler.ts`
- Request changes handler: `apps/api/src/app/request/commands/handlers/request-changes.handler.ts`
- Reject handler: `apps/api/src/app/request/commands/handlers/reject-request.handler.ts`
- Matching request count: `apps/api/src/app/request/request.repository.ts`

## Source Evidence

- [How to review data request answers from a data provider?](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000087089-how-to-review-data-request-answers-from-a-data-provider.md)

## Imported Freshdesk Content

### How to review data request answers from a data provider?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000087089-how-to-review-data-request-answers-from-a-data-provider-](https://daato.freshdesk.com/en/support/solutions/articles/103000087089-how-to-review-data-request-answers-from-a-data-provider-)

If you have requested data and the recipient submitted an answer, you will receive an email notification like this one. Click on “View the answer” to review their submission.

![Image](../../99-source-freshdesk/assets/articles/103000087089/image-001.png)

Once you are passed the log-in portal, you will directly land on your sent requests. Click on the one you would like to review.

![Image](../../99-source-freshdesk/assets/articles/103000087089/image-002.png)

On the request page, you can see the information provided. Two options are possible from there:

- You are satisfied and accept the answer
- You are not satisfied and ask for corrections.

![Image](../../99-source-freshdesk/assets/articles/103000087089/image-003.png)

**Accept the answerSimply click on “Accept the answer” in the top right corner. A confirmation message will appear.
What does that mean?
The data provided will be directly integrated into your data collection report.![Image](../../99-source-freshdesk/assets/articles/103000087089/image-004.png)**Request correction:****By clicking on “Request correction”, a window will appear on the right side so you can add a comment as to why you are not satisfied with the answer provided. You will receive a confirmation after clicking on ‘Request correction’, and your data provider will be notified. ![Image](../../99-source-freshdesk/assets/articles/103000087089/image-005.png)****
