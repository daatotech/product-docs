---
title: "Reporting Scope"
module: "ESRS"
flow: "Regulatory Context"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-overview/103000305399-consolidated-or-individual-reporting-how-to-set-it-up.md"
---

# Reporting Scope

## Purpose

This page provides regulatory context only where it affects visible product behavior in EQS Sustainability Cockpit. It should not be read as legal advice.

The product uses ESRS versions and seeded disclosure/datapoint configuration to determine which standards, disclosure requirements, and datapoints appear in the ESRS workflows.

## User Roles And Permissions

Regulatory context pages do not grant permissions. Access to ESRS workflows is controlled through ESRS module roles and reporting-structure assignments.

## Entry Points

Regulatory context appears through help links, ESRS version labels, draft-standard warnings, and workflow screens such as **Reporting**, **Gap analysis**, and **Double Materiality**.

## Main User Flow

Users select an ESRS version while creating reports or assessments. The selected version determines the available disclosure structure and can affect import/copy behavior.

## System Behavior

The core repository stores ESRS settings, disclosure settings, datapoint definitions, exclusion rules, guidance, and ESRS version records. The frontend displays warning boxes for draft standards and version labels inside report dashboards.

## Data Model

Important objects are ESRS versions, standards, disclosure requirements, datapoints, exclusion rules, guidance records, and report records referencing an ESRS version id.

## States And Statuses

ESRS versions can be active and can be configured as default. Reports store the selected version and display its translated name.

## Validation And Error Handling

Creation dialogs require an ESRS version. Copy and migration behavior can be restricted by version compatibility.

## Imports, Exports, And Integrations

Versioned ESRS content affects DMA, Gap Analysis, reporting, copy, import, and export behavior.

## Notifications

Regulatory context itself does not create notifications.

## Edge Cases

Do not turn regulatory context into product behavior that is not present in the UI. For example, XBRL context should only be described as implemented when the code or UI exposes it.

## Source Evidence

- [Consolidated or individual reporting - how to set it up?](../../99-source-freshdesk/content/esrs/esrs-overview/103000305399-consolidated-or-individual-reporting-how-to-set-it-up.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/core/src/global/global.controller.ts`
- `apps/core/src/migrations-data/esrs-*.json`
- `apps/api/src/app/esrs/esrs-version`
- `apps/frontend/src/components/modules/materialAnalysis/WarningBox`

## Imported Freshdesk Content

### Consolidated or individual reporting - how to set it up?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000305399-consolidated-or-individual-reporting-how-to-set-it-up-](https://daato.freshdesk.com/en/support/solutions/articles/103000305399-consolidated-or-individual-reporting-how-to-set-it-up-)

Before initiating the ESRS reporting process, including [double materiality](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000304368-how-to-get-started-with-the-dma.md), it is crucial to ensure that all relevant data can be consistently collected, analyzed, and reported across the entire group, including subsidiaries, business units, or locations.

To achieve this, the reporting company must define the scope of reporting and decide whether to prepare a consolidated or individual report.

According to ESRS 1, paragraph 62, sustainability reports must be prepared for the consolidated group. For instance, if the reporting company is a parent company required to prepare consolidated financial reports, the sustainability report must also be prepared for the entire group.

Subsidiaries included in the parent company's consolidated report are exempt from preparing separate sustainability reports if their information is covered in the parent company's report. However, this exemption does not apply if the subsidiary is a large, listed company, which must still prepare its own sustainability report independently.

In practice, subsidiaries often choose to publish their own sustainability reports in addition to the group report. While consolidated reporting may seem straightforward, it can be challenging in practice, especially if the group has diverse business activities or significant variations in the information to be reported. This is particularly true during the double materiality analysis, data collection as per ESRS, and the preparation of the ESRS report.

Subsidiaries utilizing the exemption must still disclose specific information:

- The name and registered office of the parent company.
- Web links to the parent company's consolidated management report, if available online.
- A statement in their management report indicating their exemption from individual sustainability reporting.

At Daato, we support you by setting up your [organizational structure](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000182011-understand-the-reporting-structure-tab.md), assigning responsible colleagues, creating common definitions, and establishing approval workflows. This ensures that all data from necessary stakeholders can be collected consistently and efficiently.

Here’s how it works in the software:

> Video: [Video Player](https://videos.sproutvideo.com/embed/1191d3b61e13edcb98/33688dce9b69af29)
