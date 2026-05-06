---
title: "Data Request Lifecycle"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Data Request Lifecycle

## Purpose

The data request lifecycle describes how a request moves from being sent, to being answered, reviewed, accepted, changed, rejected, cancelled, or scheduled for later.

## Who Can Use It

Request recipients answer requests. Request creators, admins, module managers, and relevant entity managers can review or manage requests depending on the request type and assignment context.

## Where To Find It

Use the **Requests** button in the top global navigation to open the request list. The list has **Received**, **Sent**, and **All** tabs. **Received** shows requests others sent to the user, **Sent** shows requests the user sent to others, and **All** combines both directions for an overview. Request status and available actions are shown after opening a request detail page.

## How It Works

A request is created from a report page and one or more selected contributors. It stores the source report, request report, page, selected data points, contributor, due date, creator, messages, module, and status.

In the request list, the **Received** tab shows **From**, **Subject**, **Type**, and **Status**. The **Sent** tab shows **To**, **Subject**, **Type**, and **Status**. The **All** tab shows both **To** and **From**, followed by **Subject**, **Type**, and **Status**.

Recipients open the request, fill in the requested fields, and submit it. Normal request submission changes the status from pending to review. A reviewer can accept it, request changes, cancel it, or in some cases reject it. Accepted answers are merged back into the original report.

Recurring requests create a normal first request and a scheduled future request. A background job checks scheduled requests every 15 minutes. When a scheduled send date has passed, the scheduled request becomes pending, receives a new due date based on the original time-to-due-date, sends the recipient notification, and creates the next scheduled request.

## Statuses

- Pending: the request is waiting for the recipient to answer.
- Pending overdue: the list view shows this when a pending request is past its due date.
- Review: the recipient has submitted the answer and it is waiting for review.
- Completed: the answer has been accepted or a collaboration request has completed.
- Rejected: the request was rejected.
- Canceled: the request was cancelled and can no longer be completed.
- Planned: used for request types where the recipient submits a plan or deadline before final review.
- Scheduled: a future recurring request exists but has not been sent yet.

## Cases And Rules

- Pending can move to review.
- Planned can move to review.
- Pending can move to planned when the request type uses a planning step.
- Review can move back to pending when changes are requested.
- Review can move to planned when the creator asks for a planned response.
- Canceled requests cannot be changed.
- Accepting is allowed only while the request is in review.
- Request changes are allowed while the request is in review, or for collaboration requests.
- Rejecting is allowed by the creator or contributor as long as the request is not canceled.
- Accepting one of several matching open requests can cancel the others unless the reviewer chooses to keep them open.
- Collaboration requests can complete immediately after submission and merge collaborated data points back into the base report.

## Information Saved

The request stores status dates, messages, selected data point IDs, page ID, entity path, contributor details, creator details, recurrence settings, module, request type, and additional module-specific fields.

## Notifications And Side Effects

Creating, answering, accepting, requesting changes, cancelling, rejecting, resending, and scheduling recurring requests can emit events and emails. Exact delivery depends on the mail service and the recipient's email settings.

## Implementation References

- Frontend request list: `apps/frontend/src/app/routes/Requests/index.tsx`
- Frontend request page: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Request details panel: `apps/frontend/src/components/RequestDetails.tsx`
- Request API: `apps/api/src/app/request/request.controller.ts`, `apps/api/src/app/request/request.service.ts`
- Status transitions: `apps/api/src/app/request/commands/handlers/update-status.handler.ts`
- Accept/change/reject/cancel handlers: `apps/api/src/app/request/commands/handlers/*request*.ts`
- Recurring scheduler: `apps/api/src/app/request/request.service.ts`, `apps/api/src/app/request/request.repository.ts`
- Request model: `apps/api/src/app/request/request.schema.ts`, `libs/model/src/request/request.ts`

## Source Evidence

- No Freshdesk source article mapped yet.
