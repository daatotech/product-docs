---
title: "Expired Links And Missing Requests"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000319376-request-can-t-be-found-or-activation-link-expired.md"
---

# Expired Links And Missing Requests

## Purpose

This page describes what happens when a user opens an old, broken, unavailable, or no-longer-actionable request link.

## Who Can Use It

Any request recipient can open a request email link. After the landing page, normal request access still depends on authentication and request permissions.

## Where To Find It

Recipients start from the link in the request email. Request creators who need to send a fresh link can open **Requests** from the top global navigation, find the sent request, open the request detail page, and use **Resend notification** when that action is available.

## How It Works

Request emails point to a public landing page under `/requests-lp/:requestID`. The landing page shows the organization logo or Daato logo, explains the next steps, and sends the user to the real request URL from the link.

The landing page can also read a magic-link style URL and extract the redirect URL from its token. If no redirect URL is available, it sends the user to `/`.

The real request page then tries to load the request and the requested page data. If the request is canceled, rejected, completed, outdated, or no longer available, the page limits actions or shows the available read-only information.

## Cases And Rules

- The landing page itself does not validate request status.
- If the user is not signed in when moving from the landing page to the request page, the normal login flow starts.
- Canceled requests cannot be changed.
- Rejected and completed requests disable normal answering controls.
- Outdated requests show an outdated warning and restrict normal action.
- If a needed emission factor version is missing, the request page shows a generic request-page-not-available message.
- If the backend cannot find the request or page, the frontend currently logs the error; the user-facing state may be generic rather than a dedicated missing-request screen.

## Information Saved

There is no separate "expired link" record in the platform request code. Request availability is inferred from the request ID, request status, linked report/page data, and the user's access.

## Limits And Exceptions

The current implementation does not have a complete, dedicated expired-link handling flow in the public landing page. Future documentation should distinguish intended customer support guidance from the current code behavior.

## Implementation References

- Public request landing route: `apps/frontend/src/main.tsx`
- Landing page behavior: `apps/frontend/src/app/routes/Requests/RequestsLandingPage.tsx`
- Public URL auth exception: `apps/frontend/src/context/KeycloakContext.tsx`
- Request page load and error handling: `apps/frontend/src/app/routes/Requests/UniversalRequestPage.tsx`
- Request page API: `apps/api/src/app/request/request.controller.ts`
- Request access and status checks: `apps/api/src/app/request/helpers.ts`, `apps/api/src/app/request/queries/handlers/get-request.handler.ts`

## Source Evidence

- [Request can't be found or activation link expired?](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000319376-request-can-t-be-found-or-activation-link-expired.md)

## Imported Freshdesk Content

### Request can't be found or activation link expired?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000319376-request-can-t-be-found-or-activation-link-expired-](https://daato.freshdesk.com/en/support/solutions/articles/103000319376-request-can-t-be-found-or-activation-link-expired-)

If one of the receivers of your requests cannot find your request in their emails anymore or the activation link in their email has expired (it is limited to 1 week for security reasons), there is a solution:

Simply enter the request that you sent to this receiver and use the "Resend notification" button to re-trigger the request. The receiver will then receive a new email with the request.

![Image](../../99-source-freshdesk/assets/articles/103000319376/image-001.png)
