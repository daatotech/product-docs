---
title: "Reminder Emails"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000333401-email-settings-reminders-and-how-often-they-are-sent.md"
---

# Reminder Emails

## Purpose

Reminder emails help request creators follow up with recipients when a request is still open or when recurring requests need to continue on a schedule.

## Who Can Use It

Request creators and authorized request managers can resend a request notification when the request page says the recipient is eligible for a pending notification.

## Where To Find It

Open the **Requests** button in the top global navigation, find the relevant request, and open its detail page. Eligible pending requests can show a **Resend notification** action on the request page.

## How It Works

The request page can show a resend notification action. The creator can add a message and optionally update the due date. Daato saves the new message and due date on the request, then sends another request email.

Manual resends are throttled. The backend allows only one resend email for the same request within five minutes.

Recurring requests work separately. A scheduler checks every 15 minutes for scheduled requests whose send date has passed. It turns them into pending requests, sets a due date based on the original time allowed to answer, sends the recipient notification, and creates the next scheduled request.

## Cases And Rules

- Resend is available only for pending requests when the current user is the creator, an allowed manager, an assigned entity manager, or one of the configured module-manager roles.
- A resend can include a message.
- A resend can update the due date.
- Only one resend email can be sent for the same request within five minutes.
- A recurring scheduled request must have recurrence data.
- A scheduled request cannot be sent if it is not in scheduled status.
- Super admin debug endpoints can manually run the scheduler or force a scheduled request to expire.

## Information Saved

Resend messages are added to the request message list and can update `lastMessage`, `lastMessageDate`, and `dueDate`. Recurring requests store interval count, interval unit, original request ID, scheduled send date, and the original time between send date and due date.

## Notifications And Side Effects

Manual resend publishes a request-created style event with resend information. Recurring send publishes request status and request created events, then notifies the creator that the next scheduled request exists.

## Implementation References

- Frontend resend action: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Resend endpoint: `apps/api/src/app/request/request.controller.ts`
- Resend handler and five-minute throttle: `apps/api/src/app/request/commands/handlers/resend-request.handler.ts`
- Pending-notification eligibility: `apps/api/src/app/request/queries/handlers/get-request.handler.ts`
- Recurring scheduler: `apps/api/src/app/request/request.service.ts`, `apps/api/src/app/request/request.repository.ts`
- Recurring request email event: `apps/api/src/app/request/events/handlers/recurring-request-created.handler.ts`

## Source Evidence

- [Email Settings: Reminders and how often they are sent](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000333401-email-settings-reminders-and-how-often-they-are-sent.md)

## Imported Freshdesk Content

### Email Settings: Reminders and how often they are sent

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000333401-email-settings-reminders-and-how-often-they-are-sent](https://daato.freshdesk.com/en/support/solutions/articles/103000333401-email-settings-reminders-and-how-often-they-are-sent)

The **Email Settings** area allows you to manage which types of emails you want to receive. You can configure notifications such as invitations, reminders, and status updates to better match your workflows and reduce inbox noise. These settings give you control over communication while keeping critical updates visible.

**Reminders:**

To help users stay on top of their data collection tasks and manage their workload efficiently, reminder emails are sent. Users receive reminders after receiving a data request until they answer. These reminders apply **across all modules**.

**Here's how they work...Reminder emails for Entity Managers:**

- **Weekly reminders**: Sent to users assigned as Entity Managers for all reports that include their entity, if the entity hasn’t been marked as completed.
- **Daily reminders**: Start 4 days before a report’s due date and continue until the entity is marked as completed.
- **Past-due reminders**: If the entity is still incomplete after the due date, daily reminders continue.
- **One consolidated email**: If a user manages multiple entities or reports, they receive a single summary email instead of multiple individual messages.

**Reminder emails for Dataproviders:**

- **Next-day reminders**: Sent when a PENDING request is due the next day
- **Same-day reminders**: Sent when a PENDING request is due today
- **Periodic reminders**: Sent when a PENDING request is 1, 3, 5, or 7 days past
- **Review reminders**: Sent to the request sender if a request has been in REVIEW status for 7 days
- **Multiple reminders on the same day**: Instead of sending multiple emails, a single consolidated email summarizes all requests that need attention, with a link to the requests list

![Image](../../99-source-freshdesk/assets/articles/103000333401/image-001.png)

**Can I send reminders myself?**

No, this is not possible at this time.

**Can I turn off reminders.**

Yes, you can update this in the Email settings.
