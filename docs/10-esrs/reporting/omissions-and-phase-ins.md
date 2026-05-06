---
title: "Omissions And Phase-Ins"
module: "ESRS"
flow: "Reporting"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000283934-esrs-report-step-1-1-omission-of-data-phase-in-provisions.md"
---

# Omissions And Phase-Ins

## Purpose

It explains exclusion justifications, phase-ins, omissions, and partial reporting behavior.

## User Roles And Permissions

Admin and ESRS module manager users can create and manage ESRS reports. ESRS reporters can access reporting and collect data. ESRS entity managers and entity approvers are assigned under **Reporting structure** and affect entity-level work. Data providers and collaborators receive request work when datapoints or entities are assigned to them.

## Entry Points

Open **Modules** > **ESRS** > **Reporting**, or use the ESRS side navigation item **Reporting**. Supporting screens are **Reporting structure** for entities and entity roles, **Users** for module roles, and **Requests** for received, sent, and all request work.

## Main User Flow

1. Open **Reporting**.
2. Select **New report** or **Create a new report**.
3. Choose **Regular** or **Consolidated**.
4. Enter the report name, ESRS version, and reporting period.
5. Choose whether to start with no import, copy from another ESRS report, use Double Materiality, use Gap Analysis, or, where available, import CO2 data.
6. In the report, work through **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.
7. Use **More actions** for downloads, Step 1 export, and data import management where permissions allow.

## System Behavior

A regular ESRS report stores the selected ESRS version, reporting period, optional linked Double Materiality report, optional linked Gap Analysis report, optional copied source report, optional source entities, step statuses, page blockers, disclosure selections, data point definitions, entity-specific disclosures, and data collection workflow id.

For **ESRS Simplified (Draft)**, the UI shows a warning that the draft standard is subject to change and data migration to the final ESRS is not guaranteed. In the live test, a newly started Simplified Draft report showed the four disclosure groups at 100 percent after data collection started, because no ESRS assignees or entity-level recipients were attached.

## Data Model

Core records are the ESRS disclosure report, disclosure requirement array, data point definitions, data collection workflow, report pages, requests, comments, attachments, reporting entities, and source report references.

## States And Statuses

Reporting steps use **not started**, **in progress**, **locked**, and **completed**. Disclosure requirements use **in progress**, **completed**, and **not included**. The screen labels for the four reporting steps are **Determine scope**, **Setup data collection**, **Collect & enter data**, and **Write report**.

## Validation And Error Handling

Report creation requires a name, ESRS version, and reporting period. Import choices require the related source report. Consolidated reports require at least two source ESRS reports. When excluding disclosure requirements or datapoints, the user may need to provide justifications depending on the exclusion reason.

## Imports, Exports, And Integrations

Supported report creation and management paths include Double Materiality import, Gap Analysis import, copy from existing ESRS report, consolidated reports from multiple ESRS source reports, CO2 data import for supported datapoints, data downloads, and Step 1 selection export.

## Notifications

Starting data collection can create workflow notifications and requests. Explicit request rows appear under **Requests** only when there are assigned contributors, collaborators, or entity recipients. Starting the live validation report without ESRS assignees did not create visible ESRS request rows.

## Edge Cases

Do not describe **Requests** as an ESRS-only area. It is global and can contain rows from EU Taxonomy, CO2, ESRS, and other modules. Do not describe entity managers as global module managers. Do not assume that a DMA or Gap Analysis import option appears for every ESRS version; the live Simplified Draft Gap Analysis creation did not show the optional DMA selector.

## Source Evidence

- [ESRS report, step 1 (1): omission of data & phase-in provisions](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000283934-esrs-report-step-1-1-omission-of-data-phase-in-provisions.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Reporting.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ReportingDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/CollectDataTab.tsx`
- `apps/frontend/src/components/Modals/NewEsrsReportingModal.tsx`
- `apps/frontend/src/components/Modals/ESRS/DisplayDataPointModal.tsx`
- `apps/frontend/src/components/Modals/ESRS/ExcludeDisclosureModal.tsx`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.controller.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.service.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.schema.ts`
- `libs/model/src/esrs/esrs-disclosure-reporting.ts`
- `apps/api/src/app/esrs/listeners/data-collection-worflow-status-update-listener.ts`

## Imported Freshdesk Content

### ESRS report, step 1 (1): omission of data & phase-in provisions

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000283934-esrs-report-step-1-1-omission-of-data-phase-in-provisions](https://daato.freshdesk.com/en/support/solutions/articles/103000283934-esrs-report-step-1-1-omission-of-data-phase-in-provisions)

Companies that prepare their sustainability statement in accordance with ESRS need to report information on all their material sustainability matters as required by the relevant ESRS disclosure requirements or if applicable, provide entity-specific disclosures.

There are however situations when required information doesn’t need to be reported, i.e. it can be omitted. Such situations are also known as “reasons for omissions”.

**Phase-in provisions under ESRS Delegated Act 2023:**

The ESRS offer a grace period to companies on some data points and disclosure requirements, particularly to companies with less than 750 employees. These may apply so-called phase-in provisions and opt to not report on certain data points in the first year(s).

A "Phase-in" label identifies the relevant disclosure requirements. The application of the phase-in provisions is carried out using the toggle.

![Image](../../99-source-freshdesk/assets/articles/103000283934/image-001.png)


![Image](../../99-source-freshdesk/assets/articles/103000283934/image-002.png)

Here is a list of data points and disclosure requirements that fall under this rule:


| ESRS | Disclosure Requirement | Full name of the Disclosure Requirement | Phase-in or effective date (including the first year) |
| --- | --- | --- | --- |
| ESRS 2 | SBM-1 | Strategy, business model and value chain | The undertaking shall report the information prescribed by ESRS 2 SBM-1 paragraph 40(b) (breakdown of total revenue by significant ESRS sector) and 40(c) (list of additional significant ESRS sectors) starting from the application date specified in a Commission Delegated Act to be adopted pursuant to article 29b(1) third subparagraph, point (ii), of Directive 2013/34/EU. |
| ESRS 2 | SBM-3 | Material impacts, risks and opportunities and their interaction with strategy and business model | The undertaking may omit the information prescribed by ESRS 2 SBM-3 paragraph 48(e) (anticipated financial effects) for the first year of preparation of its sustainability statement. The undertaking may comply with ESRS 2 SBM-3 paragraph 48(e) by reporting only qualitative disclosures for the first 3 years of preparation of its sustainability statement, if it is impracticable to prepare quantitative disclosures. |
| ESRS E1 | E1-6 | Gross Scopes 1, 2, 3 and Total GHG emissions | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the datapoints on scope 3 emissions and total GHG emissions for the first year of preparation of their sustainability statement. |
| ESRS E1 | E1-9 | Anticipated financial effects from material physical and transition risks and potential climate-related opportunities | The undertaking may omit the information prescribed by ESRS E1-9 for the first year of preparation of its sustainability statement. The undertaking may comply with ESRS E1-9 by reporting only qualitative disclosures for the first 3 years of preparation of its sustainability statement, if it is impracticable to prepare quantitative disclosures. |
| ESRS E2 | E2-6 | Anticipated financial effects from pollution-related impacts, risks and opportunities | The undertaking may omit the information prescribed by ESRS E2-6 for the first year of preparation of its sustainability statement. Except for the information prescribed by paragraph 40 (b) on the operating and capital expenditures occurred in the reporting period in conjunction with major incidents and deposits, the undertaking may comply with ESRS E2-6 by reporting only qualitative disclosures, for the first 3 years of preparation of its sustainability statement. |
| ESRS E3 | E3-5 | Anticipated financial effects from water and marine resources-related impacts, risks and opportunities | The undertaking may omit the information prescribed by ESRS E3-5 for the first year of preparation of its sustainability statement.The undertaking may comply with ESRS E3-5 by reporting only qualitative disclosures, for the first 3 years of preparation of its sustainability statement. |
| ESRS E4 | All disclosure requirements | All disclosure requirements | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the information specified in the disclosure requirements of ESRS E4 for the first 2 years of preparation of their sustainability statement. |
| ESRS E4 | E4-6 | Anticipated financial effects from biodiversity and ecosystem-related impacts, risks and opportunities | The undertaking may omit the information prescribed by ESRS E4-6 for the first year of preparation of its sustainability statement. The undertaking may comply with ESRS E4-6 by reporting only qualitative disclosures, for the first 3 years of preparation of its sustainability statement. |
| ESRS E5 | E5-6 | Anticipated financial effects from resource use and circular economy-related impacts, risks and opportunities | The undertaking may omit the information prescribed by ESRS E5-6 for the first year of preparation of its sustainability statement. The undertaking may comply with ESRS E5-6 by reporting only qualitative disclosures, for the first 3 years of preparation of its sustainability statement. |
| ESRS S1 | All disclosure requirements | All disclosure requirements | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the information specified in the disclosure requirements of ESRS S1 for the first year of preparation of their sustainability statement. |
| ESRS S1 | S1-7 | Characteristics of non-employee workers in the undertaking’s own workforce | The undertaking may omit reporting for all datapoints in this Disclosure Requirement for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-8 | Collective bargaining coverage and social dialogue | The undertaking may omit this Disclosure Requirement with regard to its own employees in non-EEA countries for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-11 | Social protection | The undertaking may omit the information prescribed by ESRS S1-11 for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-12 | Percentage of employees with disabilities | The undertaking may omit the information prescribed by ESRS S1-12 for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-13 | Training and skills development | The undertaking may omit the information prescribed by ESRS S1-13 for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-14 | Health and safety | The undertaking may omit the data points on cases of work-related ill-health and on number of days lost to injuries, accidents, fatalities and work-related ill health for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-14 | Health and safety | The undertaking may omit reporting on non-employees for the first year of preparation of its sustainability statement. |
| ESRS S1 | S1-15 | Work-life balance | The undertaking may omit the information prescribed by ESRS S1-15 for the first year of preparation of its sustainability statement. |
| ESRS S2 | All disclosure requirements | All disclosure requirements | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the information specified in the disclosure requirements of ESRS S2 for the first 2 years of preparation of their sustainability statement. |
| ESRS S3 | All disclosure requirements | All disclosure requirements | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the information specified in the disclosure requirements of ESRS S3 for the first 2 years of preparation of their sustainability statement. |
| ESRS S4 | All disclosure requirements | All disclosure requirements | Undertakings or groups not exceeding on their balance sheet dates the average number of 750 employees during the financial year (on a consolidated basis where applicable) may omit the information specified in the disclosure requirements of ESRS S4 for the first 2 years of preparation of their sustainability statement. |

## **Phase-in provisions under the ESRS Simplified Draft:**

Transitional provisions are also included in the ESRS Simplified Draft. However, they differ conceptually from those in the ESRS Delegated Act 2023 and are more strongly focused on so-called “wave-one” undertakings.

As a general rule: Phase-in provisions only apply from the first mandatory reporting year of an undertaking. Early voluntary application of the standard does not trigger or accelerate the start of these transition periods.

For “wave-one” undertakings (i.e. companies that were originally required to report for the first time for the financial year 2024), the following reliefs apply:

- No requirement to disclose comparative information in the first reporting year
- Full omission of certain topic areas until financial year 2026 (inclusive), in particular:- ESRS E4 (Biodiversity and ecosystems)
  - ESRS S2 (Workers in the value chain)
  - ESRS S3 (Affected communities)
  - ESRS S4 (Consumers and end-users)
- Simplifications regarding anticipated financial effects:- Qualitative disclosures may be sufficient initially for:- ESRS 2 (general disclosures on financial effects, see SBM-3 paragraph 27)
    - ESRS E1-11 (climate-related financial effects)
  - Quantitative disclosures may be postponed until 2030 for:- ESRS 2 (quantitative financial effects, see SBM-3 paragraph 27)
    - ESRS E1-11 (climate-related financial effects), except for certain minimum disclosure requirements
- Additional targeted reliefs, for example:- Postponement of quantitative disclosures on “substances of concern” (ESRS E2-5) until 2030
  - Reliefs for social datapoints (ESRS S1) until 2026, in particular for:- S1-6 (remuneration / social metrics)
    - S1-7 (non-EEA-related disclosures)
    - S1-10 to S1-13 (e.g. social protection, training, diversity-related metrics)
    - Parts of S1-14 (health and safety, especially regarding non-employee workers)

These provisions show that the Simplified Draft follows a more gradual implementation approach, giving undertakings additional time to implement complex and data-intensive requirements.


```
Please note that the ESRS Simplified Draft is still under development, and the final phase-in provisions may change during the legislative process.
```

**No information to disclose:**

- Where policies, actions, and targets do not exist because they have not been adopted, implemented, or set, the company must disclose the reasons for this and may provide a time horizon for when it plans to adopt them, in accordance with ESRS 1 par. 33.
- Disclosure of information on processes for engaging affected stakeholders about impacts and on processes to remediate negative impacts and channels for affected stakeholders to raise concern: This applies to disclosure requirements of the topical standards related to the own workforce (S1-2, S1-3), workers in the value chain (S2-2, S2-3), affected communities (S3-2, S3-3) and consumers and end-users (S4-2, S4-3). Where these processes do not exist because the company has not adopted them, the company needs to disclose that this is the case and it may provide a time horizon in which it plans to adopt them. The company is not required to provide reason for not having adopting the processes.
- If the company has not adopted a transition plan for climate change mitigation, it should nevertheless disclose, in accordance with ESRS 1 par. 32, whether it intends to adopt one in the future and, if so, provide a time horizon.

**Not material:**

- Disclosure of information required by the disclosure requirement related to metrics (including its individual data points) does not need to reported if the information is not material (ESRS 1 par. 34): Companies can opt to omit information on metrics if these are not material. The "Mark as non-material" label identifies disclosure requirements that can be completely excluded.

**FAQs:How do DRs work when applying 'no information to disclose'?**

When a user excludes a Disclosure Requirement by selecting **"no information to disclose"**, a specific behaviour is triggered for certain DRs. These DRs contain content that typically requires the user to disclose actions, targets, metrics, or similar elements. To ensure transparency even in exclusion, "additional" or "alternative" datapoints are displayed when these DRs are excluded.

- **When the DR is included:**- All standard DPs are visible.
  - The additional DPs linked to the excluded state are **not shown**.
- **When the DR is excluded with 'no information to disclose':**- All standard DPs are **excluded**.
  - The **additional DPs** relevant to the excluded state become **visible and are included**.
  - The status of the DR automatically changes to **"Partial" and a label "Partial reporting" is added to the DR**, reflecting the presence of limited but required context.

![Image](../../99-source-freshdesk/assets/articles/103000283934/image-003.jpeg)

- **When the DR should be entirely excluded:**- to exclude all DPs the user can manually exclude those additional DPs, which triggers the complete exclusion of the DR
- **When the DR in 'partial reporting' is re-included:**- The additional DPs related to the exclusion are automatically **removed**.
  - The original DPs of the included DR are included
