---
title: "CSRD And ESRS"
module: "ESRS"
flow: "Regulatory Context"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-overview/103000305395-the-csrd-and-the-esrs-standards-what-who-when.md"
---

# CSRD And ESRS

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

- [The CSRD and the ESRS standards - what, who, when?](../../99-source-freshdesk/content/esrs/esrs-overview/103000305395-the-csrd-and-the-esrs-standards-what-who-when.md)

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

### The CSRD and the ESRS standards - what, who, when?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000305395-the-csrd-and-the-esrs-standards-what-who-when-](https://daato.freshdesk.com/en/support/solutions/articles/103000305395-the-csrd-and-the-esrs-standards-what-who-when-)

## What is CSRD?

The **Corporate Sustainability Reporting Directive (CSRD)** is an EU regulation that requires companies to report on their environmental, social, and governance (ESG) impact.

It aims to make sustainability data:

- More **transparent**
- More **comparable**
- More **reliable**


## What are ESRS?

The **European Sustainability Reporting Standards (ESRS)** define **what you need to report under CSRD**. ESRS were developed in response to the need for more consistent and comparable sustainability reporting across the EU. Prior to their introduction, sustainability reporting varied significantly in scope, detail, and quality, making it difficult for stakeholders to assess and compare companies' sustainability performance.

The ESRS provide a structured framework covering:

- **Environmental topics** (e.g. climate, biodiversity)
- **Social topics** (e.g. workforce, communities)
- **Governance topics** (e.g. business conduct)

Important: Companies are only required to report on topics that are **material** to their business, based on a **double materiality assessment**.

![Image](../../99-source-freshdesk/assets/articles/103000305395/image-001.png)


## What’s New (Simplified ESRS)

The EU is currently working on **simplifying ESRS requirements** to reduce complexity.

At this stage, the simplified ESRS is still in draft form and has not yet been formally adopted. The European Commission is expected to adopt the final version around mid-2026, after which it will form the basis for future reporting requirements.

Expected changes include:

- Fewer mandatory datapoints
- Stronger focus on material information
- Improved alignment with international standards


## Who Needs to Report?

Under the updated CSRD scope, reporting requirements focus on the largest companies.

CSRD applies to:

- **EU companies with more than 1,000 employees and €450M+ net turnover**
- **Parent companies of large groups** meeting these thresholds
- **Non-EU companies** with significant activity in the EU


## What is a “Large Company”?

The definition of “large company” has changed in the context of CSRD.

While the general accounting definition (based on size criteria) still exists, CSRD now primarily applies to companies that:

- Have **more than 1,000 employees**
- Generate **more than €450M in net turnover**

This means that fewer companies are now in scope compared to earlier versions of the regulation.


## When Do You Need to Report?

The CSRD is being implemented in phases. Recent regulatory updates (Omnibus) have introduced changes to both scope and timeline.

Current expectations:

- **2025–2026**: Reporting obligations may still apply to companies previously in scope (e.g. under NFRD), depending on national implementation
- **From financial year 2027 (expected)**: Companies under the updated CSRD scope begin reporting
- **Later phases**: Non-EU companies follow based on their level of activity in the EU

The updated thresholds have been politically agreed at EU level. Final legal adoption is expected following formal approval and publication.

*Note:* Member States may allow temporary exemptions for certain companies (e.g. former “Wave 1” companies falling below the new thresholds) for the 2025 and 2026 reporting years.


## What Should You Do Now?

To prepare for CSRD reporting:

- Conduct a **double materiality assessment**
- Identify relevant **ESRS disclosures**
- Set up **data collection processes**
- Align internal stakeholders (e.g. sustainability, finance, compliance)


## Key Takeaway

- **CSRD** makes sustainability reporting mandatory
- **ESRS** defines what needs to be reported
- Reporting focuses on **material topics**, not all possible disclosures
- Early preparation helps avoid complexity later
