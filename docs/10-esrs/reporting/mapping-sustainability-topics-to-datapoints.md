---
title: "Mapping Sustainability Topics To Datapoints"
module: "ESRS"
flow: "Reporting"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000339970-mapping-of-sustainability-topics-to-esrs-data-points.md"
---

# Mapping Sustainability Topics To Datapoints

## Purpose

It explains how DMA material topics can influence disclosure and datapoint inclusion.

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

- [Mapping of Sustainability Topics to ESRS Data Points](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000339970-mapping-of-sustainability-topics-to-esrs-data-points.md)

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

### Mapping of Sustainability Topics to ESRS Data Points

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000339970-mapping-of-sustainability-topics-to-esrs-data-points](https://daato.freshdesk.com/en/support/solutions/articles/103000339970-mapping-of-sustainability-topics-to-esrs-data-points)

The mapping for the ESRS Delegated Act 2023 is based on the document "Mapping Sustainability Matters with Disclosure Requirements" (ID 177), published by EFRAG. It establishes a direct connection between the sustainability topics from ESRS 1 AR 16 and the specific disclosure requirements of the thematic ESRS standards. Once a topic is deemed material, the corresponding disclosure requirements of the relevant ESRS must be fulfilled (ESRS 1 Sec. 30).

> Video: [HeyGen video player](https://app.heygen.com/embeds/77802d56f2f246d3ba3ba5eac2f37d7d)

A unique feature of the EQS Sustainability Cockpit is the additional mapping down to the data point level. This has been audited by DDP auditors as part of the PS880 audit and enables an accurate and detailed representation of the relevant data points.


### **Benefits of the Mapping**

- **Automatic selection** of relevant disclosure requirements and data points based on your individual materiality assessment
- **Precise and detailed mapping** at data point level
- **Reduced workload** through a predefined scope
- **Full flexibility**: Option to include or exclude disclosure requirements and data points individually and adjust the selection at any time

By combining the standardized EFRAG mapping with additional, practice-oriented assignments, EQS Sustainability Cockpit simplifies the reporting process in an automated way. This enables you to efficiently and reliably fulfill your disclosure requirements.

**Example**

ESRS E2 - Pollution
Substances of concern: Material
Substances of very high concern: Not Material

![Image](../../99-source-freshdesk/assets/articles/103000339970/image-001.jpeg)

While EFRAG assigns both sustainability topics of the entire disclosure requirement E2-5, Daato provides a more detailed assignment at the data point level. The data points under §34 can clearly be assigned to the sustainability topic 'Substances of concern,' while the data points under §35 are clearly assigned to the topic 'Substances of very high concern.' Additionally, the data points under ESRS 2 MDR-M 77 a (Methods and Validation) are relevant once at least one of the two sustainability topics is classified as material and must be reported. They can only be excluded if neither 'Substances of concern' nor 'Substances of very high concern' are considered material.

The topics are directly assigned to the corresponding data points:

![Image](../../99-source-freshdesk/assets/articles/103000339970/image-002.jpeg)


### **Mapping under the Simplified ESRS Draft**

Please note that for the Simplified ESRS Draft, there is currently no official mapping between sustainability matters and disclosure requirements or data points.

The mapping implemented in the EQS Sustainability Cockpit for the Simplified Draft is therefore not based on an official source, but follows the same conceptual approach and structure as the EFRAG mapping developed for the ESRS Delegated Act 2023.

This means:

- Sustainability matters are linked to disclosure requirements and data points based on their thematic alignment and underlying logic
- The mapping is designed to provide guidance and orientation for your reporting process
- It reflects best practice based on the existing ESRS framework, but is not authoritative

As the Simplified ESRS Draft is still under development, structures and data points may change, and the mapping may be updated accordingly once official guidance becomes available.

![Image](../../99-source-freshdesk/assets/articles/103000339970/image-003.png)

- **How are data points handled that cannot be clearly assigned to a specific sustainability matter?**If a clear assignment to a specific sustainability matter is not possible, or if the data point covers an entire sustainability area (e.g., Climate), the data point is assigned to all relevant subtopics within that area. This means that a data point will only be excluded if none of the relevant sustainability matters (e.g. "Climate Change Adaptation", "Climate Change Mitigation" and "Energy" within the Climate area) are material.

- **Why are the data points related to energy not deactivated if 'Energy' is not classified as material?**
  The data points related to 'Energy' are not deactivated, even if the sustainability matter 'Energy' is not classified as material in the Double Materiality Analysis, because the EFRAG document under E1 'Climate Change' in point (a) establishes that the topics 'Energy' and 'Climate Change Mitigation' are linked. This specifically applies to the data points in the disclosure requirement E1-5 'Energy Consumption and Mix' which cover aspects of energy consumption related to climate protection. Therefore, these data points are only excluded if both the matter of 'Energy' and the matter of 'Climate Change Mitigation' are not classified as material.

- ****Where can I view the complete mapping of sustainability topics to data points?****Upon request, we are happy to provide you with the full mapping of the relevant data points. Simply reach out to our support team at [support@daato.net](mailto:support@daato.net).

- **The mapping of the results of the materiality analysis to the ESRS disclosure requirements and data points does not make sense.**Our mapping has been reviewed by the auditor DDP as part of the PS880 audit against the ESRS and the EFRAG mapping document and fully covers all the requirements mentioned therein. The fact that Daato offers the mapping down to the data point level at all is a unique selling point. Many only offer this at the level of the disclosure requirements.
