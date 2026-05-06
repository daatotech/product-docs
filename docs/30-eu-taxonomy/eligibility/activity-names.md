---
title: "Activity Names"
module: "EU Taxonomy"
flow: "Eligibility"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000312648-individual-name-for-the-activity.md"
---

# Activity Names

## Purpose

Activity names and descriptions help users identify the company-specific business activity behind a selected EU Taxonomy activity. They make later assessment, requests, review, analytics, and export easier to understand.

## User Roles And Permissions

- Entity managers and module managers can edit activity descriptions in contexts where they can enter EU Taxonomy data.
- Approvers can review activity names and descriptions as part of the review workflow.

## Entry Points

- Open **EU Taxonomy** from **Modules**.
- Open the relevant report/entity from **Reports**.
- Open **Eligibility** and add or edit a selected activity in the activity table.

## Main User Flow

1. Add a taxonomy activity from **Add activity**.
2. Find the selected activity in the Eligibility table.
3. Enter a description in **Description of activity by the company**.
4. Continue with minimum safeguards, alignment, and financial information for that activity.

## System Behavior

- The selected taxonomy activity keeps its official taxonomy code and EU classification.
- The user-provided description is displayed in later activity cards and assessment pages.
- Requests sent from an activity question include the activity description in the request name.

## Data Model

- The activity record stores the taxonomy activity, environmental topic, taxonomy code, and company-specific description.
- Request names can include the activity description and taxonomy code so the receiver understands what the question refers to.

## States And Statuses

- A selected activity can exist with an empty or incomplete description.
- Step completion depends on the broader assessment requirements, not only on the description field.

## Validation And Error Handling

- Users can edit the description directly in the table.
- If the description is unclear, downstream request and review screens are harder to interpret; the product does not replace it automatically with a business-specific label.

## Imports, Exports, And Integrations

- The activity description appears in assessment cards, request names, review contexts, analytics, and export-related views where activity context is needed.

## Notifications

- Editing activity names or descriptions does not send notifications.
- Requests sent from questions can include the activity description in request notifications.

## Edge Cases

- The same official taxonomy activity can appear under multiple environmental topics, so the description should distinguish the user's actual business activity.

## Source Evidence

- [Individual name for the activity](../../99-source-freshdesk/content/eu-taxonomy/eligibility-assessment/103000312648-individual-name-for-the-activity.md)

## Code Exploration Checklist

- Activity description field validated in live UI.
- Activity naming impact on assessment cards and request names documented.
- Downstream activity context reviewed.

## Imported Freshdesk Content

### Individual name for the activity

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312648-individual-name-for-the-activity](https://daato.freshdesk.com/en/support/solutions/articles/103000312648-individual-name-for-the-activity)

After selecting a taxonomy activity under which one of your business activities falls, you can give it an individual name.

**Why should you do this?**

As a company, you can list multiple sub-activities under a taxonomy activity. For example, if you produce different types of cement, it is possible that one of the products meets the technical screening criteria for substantial contribution to an environmental objective and the DNSH (Do No Significant Harm) criteria, thus being taxonomy-compliant, while another product in your portfolio may not meet these criteria and is only taxonomy-eligible.

In this case, you should create two sub-activities under the taxonomy activity "Manufacture of cement," one labeled as "Climate-neutral cement" and the other as "Conventional cement."
