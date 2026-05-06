---
title: "Collaboration"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000319383-the-collaboration-feature.md"
---

# Collaboration

## Purpose

Collaboration lets users discuss, attach files, tag other users, and send focused requests around specific data points or questionnaire sections.

## Who Can Use It

Users who can access the relevant report or request can see collaboration information. Whether they can edit, comment, upload, or submit depends on the request status, module permissions, and whether they are the recipient or reviewer.

## Where To Find It

Collaboration starts from the module page where the relevant data point or questionnaire section is shown. Users click the visible collaboration or comment action on that data point, or open the request detail page from **Requests** in the top global navigation to review request-level messages and submitted context.

## How It Works

Daato supports collaboration at two levels. Request-level messages are stored on the request and shown through the messages drawer. Data-point-level collaboration is stored through report events and metadata, including comments and attached files.

Collaboration requests can be created for selected data points or collaboration-card data points on a page. When a collaborator submits the request, Daato can mark it completed and merge only the collaborated data points back into the base report.

Comments can tag users. Tagged-comment emails are controlled by the tagged comment email setting.

## Cases And Rules

- Request messages can be added when resending a reminder, rejecting a request, or asking for changes.
- Data point comments and files are shown through metadata drawers and action badges.
- Attachments can be added and removed; removed files are filtered out of the displayed file list.
- Collaboration requests can complete immediately after submission instead of waiting for a separate accept step.
- Canceled, rejected, completed, or non-incoming requests can disable file/comment editing in request-specific forms.
- User tagging filters available users by module, accepted permissions, contributors, and entity users.

## Information Saved

Request-level messages are saved on the request. Data-point comments, file attachment events, and removal events are saved in report event history and interpreted when the UI displays the data point.

## Notifications And Side Effects

Tagged comments can send tagged-comment emails. Collaboration request completion can merge collaborated values back into the base report and log request status updates.

## Implementation References

- Request page actions: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Request messages: `apps/frontend/src/components/RequestDetails.tsx`, `apps/frontend/src/components/Drawer/customDrawers/MessagesDrawer.tsx`
- Data point metadata drawer: `apps/frontend/src/components/Drawer/customDrawers/DataPointMetaDataDrawer/*`
- Comment input and tagging: `apps/frontend/src/components/inputs/CommentInput.tsx`
- File display/removal logic: `apps/frontend/src/components/Drawer/customDrawers/DataPointMetaDataDrawer/tabs/FilesTab.tsx`
- Collaboration data point helpers: `apps/api/src/app/reports/parser/parser-helper.ts`
- Collaboration submit merge: `apps/api/src/app/request/commands/handlers/update-status.handler.ts`
- Tagged comment mail checks: `apps/api/src/app/mail/mail.service.ts`

## Source Evidence

- [The collaboration feature](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000319383-the-collaboration-feature.md)

## Imported Freshdesk Content

### The collaboration feature

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000319383-the-collaboration-feature](https://daato.freshdesk.com/en/support/solutions/articles/103000319383-the-collaboration-feature)

Our collaboration feature (the "Collaboration" feature) allows you to involve one or multiple colleagues in working on a data point.

Simply click on "Collaborate":

![Image](../../99-source-freshdesk/assets/articles/103000319383/image-001.png)

Then select the people who should contribute:

![Image](../../99-source-freshdesk/assets/articles/103000319383/image-002.png)

All contributors will receive an invitation and can add their input to the response.

As the initiator, you will then see the contributions as shown in the screenshot below and can draft a final response from the various inputs.

![Image](../../99-source-freshdesk/assets/articles/103000319383/image-003.png)

![Image](../../99-source-freshdesk/assets/articles/103000319383/image-004.png)

**Are the responses automatically transferred to the final answer fields?**

No. The collaboration feature is not designed to automatically transfer responses into the final text field. Many of our customers use it, for example, to gather input from multiple experts who provide different answers and then create a consolidated response from the various parts.

**Why don’t I need to "accept" collaboration responses in the Requests tab?**

Because the responses are not directly transferred into the final text field. Instead, they are displayed as suggestions below the final text field. As the sender of the query, you can then decide whether to transfer them into the final answer field.
