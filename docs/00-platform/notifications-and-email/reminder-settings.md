---
title: "Email Settings"
module: "Platform"
flow: "Notifications And Email"
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Email Settings

## Purpose

Email settings let each user choose which types of notification emails they want to receive.

## Who Can Use It

Signed-in users can open their own email settings page and change their own notification preferences.

## Where To Find It

Open the profile avatar menu in the top global navigation and choose **Email Settings**. This opens the **Email Settings** page where personal notification email switches can be changed.

## How It Works

The page loads the user's saved settings. Every known notification type is shown as a switch with a short explanation. If a setting has never been saved, Daato treats it as enabled. The page also states that some essential emails cannot be turned off.

When a user changes a switch, the frontend updates the switch immediately and sends the change to the API. If saving fails, the frontend reverts the switch and shows an error.

The mail service checks a user's settings before sending many notification types. If no settings record exists, or if a specific notification type is missing, the notification is allowed. Only an explicit `false` turns it off.

## Notification Types

The current page includes toggles for new data requests, data request reminders, change requests, cancelled requests, rejected requests, entity completion, entity reopen, disclosure assignment, new entity added, ESRS new data, ESRS data collection, entity removed, tagged comments, supplier invitations, grievance reports, grievance assignments, remedial actions, code of conduct agreement, self-assessment questionnaire request, preventive measures request, approval pending reminder, decarbonization, and disclosure reporting data collection.

## Cases And Rules

- Missing settings are enabled by default.
- Missing individual notification types are enabled by default.
- A saved value of `false` suppresses that notification type when the mail service checks it.
- Each change is recorded in a simple setting activity history with enabled or disabled action.
- The API accepts any string setting name, so the frontend list is the practical source of the available user-facing settings.

## Information Saved

Email settings are stored by user ID and email. The settings object stores notification type names with boolean values. A separate activity record stores the user ID, timestamp, action, and setting name for each change.

## Implementation References

- Frontend settings page: `apps/frontend/src/app/routes/Profile/EmailSettings.tsx`
- Mail settings API: `apps/api/src/app/mail/mail.controller.ts`
- Email settings service: `apps/api/src/app/mail/settings/email-settings.service.ts`
- Email settings repository and schemas: `apps/api/src/app/mail/settings/email-settings.repository.ts`, `apps/api/src/app/mail/settings/email-settings.schema.ts`, `apps/api/src/app/mail/settings/email-setting-activity.schema.ts`
- Mail send checks: `apps/api/src/app/mail/mail.service.ts`

## Source Evidence

- No Freshdesk source article mapped yet.
