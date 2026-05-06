---
title: "Sending Supplier Requests"
module: "Supply Chain Sustainability"
flow: "Supplier Requests"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/supply-chain-risk/supplier-management/103000364701-sending-requests-to-suppliers-in-the-supply-chain-module.md"
---

# Sending Supplier Requests

## Purpose

Canonical product-behavior page for Sending Supplier Requests. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Sending Requests to Suppliers in the Supply Chain Module](../../99-source-freshdesk/content/supply-chain-risk/supplier-management/103000364701-sending-requests-to-suppliers-in-the-supply-chain-module.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Sending Requests to Suppliers in the Supply Chain Module

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000364701-sending-requests-to-suppliers-in-the-supply-chain-module](https://daato.freshdesk.com/en/support/solutions/articles/103000364701-sending-requests-to-suppliers-in-the-supply-chain-module)

In the Supply Chain module, you can send different types of requests to your suppliers, such as self-assessments (SAQ), preventative measures, or remedial actions. These requests help collect information, ensure compliance, and track follow-up actions from suppliers.


### Prerequisites

Before sending a request, make sure that:

- The supplier profile includes a **valid contact email address**.
- There is **no identical request already open** for that supplier (status “In Review”).

If these conditions are not met, the system will not allow you to send a new request.


### How to Send a Request

Once the prerequisites are fulfilled:

1. Open the **supplier profile**.
2. Click the **Actions** button.
3. Select the **type of request** you want to send (SAQ, Preventative Measures, or Remedial Actions).
4. Follow the on-screen steps for that request type.
5. Click **Send** to issue the request.


### Important Notes

- If a **self-assessment (SAQ)** request is still under review, the **Preventative Measures** option will be greyed out. It only becomes available after the SAQ is completed.
- If **admins** are saved as the **supplier contact email**, they will **not** be able to respond to or submit requests. The email will be stored, but replies will not work. If customers want admins to handle supplier requests, inform them that this is not possible.
- If **module managers** are saved as the **supplier contact email**, they **can** respond to and submit requests.

This process ensures that the right people receive and respond to supplier requests while avoiding duplicate or conflicting submissions.
