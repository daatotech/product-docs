---
title: "XBRL Tagging"
module: "ESRS"
flow: "Regulatory Context"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-overview/103000396266-xbrl-tagging-of-csrd-reports.md"
---

# XBRL Tagging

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

- [XBRL-Tagging of CSRD Reports](../../99-source-freshdesk/content/esrs/esrs-overview/103000396266-xbrl-tagging-of-csrd-reports.md)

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

### XBRL-Tagging of CSRD Reports

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000396266-xbrl-tagging-of-csrd-reports](https://daato.freshdesk.com/en/support/solutions/articles/103000396266-xbrl-tagging-of-csrd-reports)

**How EQS will provide CSRD tagging in the future**

In the future, EQS will provide CSRD tagging as a combination of the EQS Sustainability Cockpit and the EQS Tagging Service.

The EQS Sustainability Cockpit supports the preparatory steps of CSRD/ESRS reporting, in particular the double materiality assessment, structured data collection, and the creation of the report. Based on the completed report, the EQS Tagging Service will then perform the digital tagging.

The EQS Tagging Service is a separate service and is not part of the software offering. It must therefore be commissioned separately.

The EQS Tagging Service has been the market leader in ESEF tagging in Germany for years. EQS will bring this experience to CSRD tagging in the future as well.

What the planned process will look like

1. Companies carry out the relevant steps of CSRD/ESRS reporting in the EQS Sustainability Cockpit.

2. Material topics, data points, and report content are structured and prepared there for report creation.

3. The completed report forms the basis for digital tagging.

4. The EQS Tagging Service then carries out the tagging of the report in the regulatory format required at that time.

**Why the service is not yet available**

The CSRD tagging service is not yet offered as a regular service because there is still no new relevant taxonomy for digital tagging for the revised ESRS.

The ESRS have been revised. The previous taxonomy referred to the earlier version of the standards and is therefore not the basis for future standardized CSRD tagging based on the revised ESRS.

According to the current status, a new relevant taxonomy is not expected before end of 2027 or beginning of 2028. Until this basis is available, CSRD tagging cannot yet be offered as a regular service.

**What companies can already do with EQS today**

Regardless of the future tagging requirements, companies can already use EQS today to cover the key upstream steps of CSRD/ESRS reporting. This includes in particular the double materiality assessment, structured data collection, and the creation of the report.

This allows companies to establish and structure their reporting processes already now and prepare specifically for future tagging requirements.

**Summary**

In the future, EQS will provide CSRD tagging as a combination of the Sustainability Cockpit and the EQS Tagging Service. The Sustainability Cockpit supports the upstream reporting steps, while the EQS Tagging Service will later perform the digital tagging of the completed report. The EQS Tagging Service is a separate service and must be commissioned separately.

At present, this service is not yet offered as a regular service, as there is still no new relevant taxonomy for digital tagging for the revised ESRS.
