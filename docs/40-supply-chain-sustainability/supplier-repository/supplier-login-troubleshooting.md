---
title: "Supplier Login Troubleshooting"
module: "Supply Chain Sustainability"
flow: "Supplier Repository"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/supply-chain-risk/supplier-management/103000333190-are-your-suppliers-having-trouble-logging-in.md"
---

# Supplier Login Troubleshooting

## Purpose

Canonical product-behavior page for Supplier Login Troubleshooting. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

## User Roles And Permissions

To be enriched from the codebase.

## Entry Points

To be enriched from the codebase.

## Main User Flow

To be enriched from the codebase.

## System Behavior

To be enriched from the codebase.

## Data Model

To be enriched from the codebase.

## States And Statuses

To be enriched from the codebase.

## Validation And Error Handling

To be enriched from the codebase.

## Imports, Exports, And Integrations

To be enriched from the codebase.

## Notifications

To be enriched from the codebase.

## Edge Cases

To be enriched from the codebase.

## Source Evidence

- [Are your suppliers having trouble logging in?](../../99-source-freshdesk/content/supply-chain-risk/supplier-management/103000333190-are-your-suppliers-having-trouble-logging-in.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Are your suppliers having trouble logging in?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000333190-are-your-suppliers-having-trouble-logging-in-](https://daato.freshdesk.com/en/support/solutions/articles/103000333190-are-your-suppliers-having-trouble-logging-in-)

If your suppliers contact you because they are having trouble logging into Daato, this information should hopefully help you.

This is how the invitation and login process in Daato works:

**Invitation Email**

- The invitation email includes a unique link.
- The link directs the user to a page where they can set up their password.
- Setting up the password confirms the user's invitation.
- Invitation link is valid for 7 days.

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-001.jpeg)

- If a user does not click on the invitation link early enough they will land on a page telling them that the link has expired.
- This is explained directly in the invitation email to avoid user confusion. The included message also reiterates that the original email address to which the invitation was sent needs to be used when signing in on the Daato home page that the link in the email links to. This is to prevent confusion among suppliers, for whom the general (*info@somesupplier.com*) email address was used and later the message was forwarded.

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-002.png)

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-003.jpeg)

**Accessing the Tool**

- Users must provide their email address to access the tool.
- If the email address belongs to a user who hasn't accepted their invitation:- The user is redirected to a page to provide a one-time code.
  - A one-time code is sent to the user's email.
  - Upon entering the code, the user is directed to the password setup page.

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-004.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-005.png)

- If the email address belongs to a user who has already confirmed their invitation:- The user is directed to a login page.
  - The user can enter their password or choose to log in using a one-time code.
  - If the one-time code option is selected, a code is sent to the user's email.

![Image](../../99-source-freshdesk/assets/articles/103000333190/image-006.jpeg)

**Data Request Notifications**

- Invited users who haven't accepted their invitations can still receive data requests.
- When such a user receives a request, they get an email notification with a link to the request's page.
- Before accessing the request page, the user must go through the authentication flow described in section 3.

**One-Time Codes**

- One-time codes do not expire over time.
- Each one-time code can only be used once.
