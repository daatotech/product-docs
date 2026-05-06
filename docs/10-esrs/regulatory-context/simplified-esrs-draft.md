---
title: "Simplified ESRS Draft"
module: "ESRS"
flow: "Regulatory Context"
status: code-and-live-partially-validated
source_count: 0
source_articles: []
---

# Simplified ESRS Draft

## Purpose

This page provides regulatory context only where it affects visible product behavior in EQS Sustainability Cockpit. It should not be read as legal advice.

The live ESRS creation dialogs on 2026-05-06 defaulted to **ESRS Simplified (Draft)** and displayed a warning that the standard is a draft, subject to change, and may require later adjustments.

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

- No Freshdesk source article mapped yet.

Validation evidence: Partially live-validated on 2026-05-06 in `https://hop-ass.daato.io`: the related screen, modal, or navigation was checked, but the full downstream user flow was not completed end to end because it requires additional assigned users, source reports, or data volume.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/core/src/global/global.controller.ts`
- `apps/core/src/migrations-data/esrs-*.json`
- `apps/api/src/app/esrs/esrs-version`
- `apps/frontend/src/components/modules/materialAnalysis/WarningBox`
