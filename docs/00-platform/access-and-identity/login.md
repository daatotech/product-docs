---
title: "Login"
module: "Platform"
flow: "Access And Identity"
status: enriched-from-codebase-platform-pass
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/log-in-process/103000331755-this-is-how-you-or-other-users-can-log-into-daato.md"
---

# Login

## Purpose

Login controls access to Daato. Users must be authenticated before using normal product pages, and their roles decide which pages and actions are available after login.

## Who Can Use It

All regular product users must sign in through the configured Keycloak organization. Public grievance pages and the data request landing page are exceptions; they can be opened before the normal login flow starts.

## Where To Find It

Users reach login automatically when they open a protected Daato page without a valid session. Request emails can first open a branded request landing page, which then sends the user to the real request page after the normal authentication flow.

## How It Works

The frontend starts Keycloak when the app loads. For protected pages it uses a required-login flow. If the user already has a usable token, the app restores the session and continues. If the token needs renewal, the app refreshes it before API calls.

The app keeps the current token and refresh token in browser storage. API calls add the token automatically. When a request takes too long or the user changes pages, some in-flight GET requests can be cancelled.

After login, the app decides where to send the user. It can return them to the last visited module, send them to the module overview, send them to requests when no module access is available, or send consulting client managers to their reports view.

## Cases And Rules

- Protected pages require login.
- Public grievance pages and request landing pages are public entry points.
- A signed-in user without usable permissions sees an unauthorized page and the app clears the local session.
- A route can require a specific permission. If the user lacks it, the frontend redirects them to a fallback route.
- Some routes have extra conditions, for example consulting client managers are redirected away from normal reporting structure access.
- Development, production, and custom domains can resolve different API and Keycloak base URLs.
- A feature flag can switch the frontend to use an authentication proxy instead of the default auth subdomain.

## Information Saved

The browser stores the current access token and refresh token. The token also carries user details used by the frontend, including user ID, email, roles, organization, and saved language.

## Limits And Exceptions

The public request landing page does not itself verify whether a request is still valid. It mainly shows a branded handoff page and sends the user to the target request URL. The request page then loads the request data and decides what can be shown.

## Implementation References

- Frontend route setup: `apps/frontend/src/main.tsx`
- Login setup and public URL exceptions: `apps/frontend/src/context/KeycloakContext.tsx`
- User/token shape exposed to the frontend: `apps/frontend/src/hooks/useKeycloak.ts`
- API wrapper and token refresh: `apps/frontend/src/hooks/useApi.ts`
- API and Keycloak base URL resolution: `apps/frontend/src/app/common/consts.ts`
- Permission route helper: `apps/frontend/src/components/ProtectedRoute.tsx`

## Source Evidence

- [This is how you or other users can log into Daato](../../99-source-freshdesk/content/general-settings-and-configuation/log-in-process/103000331755-this-is-how-you-or-other-users-can-log-into-daato.md)

## Imported Freshdesk Content

### This is how you or other users can log into Daato

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000331755-this-is-how-you-or-other-users-can-log-into-daato](https://daato.freshdesk.com/en/support/solutions/articles/103000331755-this-is-how-you-or-other-users-can-log-into-daato)

When visiting this page, you are probably asking yourself how your colleagues will be invited to Daato and can access the system. Here we explain how this works.

****User Invitation****

Users cannot sign up to the system independently. They can only be invited through the **Users** button in the top global navigation and then receive an invitation via email, containing a link to set up their password and login to the system.

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-001.png)

**Invitation Email**

- The invitation email includes a unique link.
- The link directs the user to a page where they can set up their password.
- Setting up the password confirms the user's invitation.
- Invitation link is valid for 7 days.

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-002.jpeg)

- If a user does not click on the invitation link early enough they will land on a page telling them that the link has expired.
- This is explained directly in the invitation email to avoid user confusion. The included message also reiterates that the original email address to which the invitation was sent needs to be used when signing in on the Daato home page that the link in the email links to. This is to prevent confusion among suppliers, for whom the general (*info@somesupplier.com*) email address was used and later the message was forwarded.

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-003.png)

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-004.jpeg)

**Accessing the Tool**

- Users must provide their email address to access the tool.
- If the email address belongs to a user who hasn't accepted their invitation:- The user is redirected to a page to provide a one-time code.
  - A one-time code is sent to the user's email.
  - Upon entering the code, the user is directed to the password setup page.

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-005.png)

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-006.png)

- If the email address belongs to a user who has already confirmed their invitation:- The user is directed to a login page.
  - The user can enter their password or choose to log in using a one-time code.
  - If the one-time code option is selected, a code is sent to the user's email.

![Image](../../99-source-freshdesk/assets/articles/103000331755/image-007.png)

**Data Request Notifications**

- Invited users who haven't accepted their invitations can still receive data requests.
- When such a user receives a request, they get an email notification with a link to the request's page.
- Before accessing the request page, the user must go through the authentication flow described in section 3.

**One-Time Codes**

- One-time codes do not expire over time.
- Each one-time code can only be used once.
