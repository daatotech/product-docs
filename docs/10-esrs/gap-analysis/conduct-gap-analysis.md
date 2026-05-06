---
title: "Conduct Gap Analysis"
module: "ESRS"
flow: "Gap Analysis"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/gap-analysis/103000309506-conduct-your-gap-analysis.md"
---

# Conduct Gap Analysis

## Purpose

Gap Analysis helps users assess whether required ESRS datapoint information is available before or alongside ESRS reporting. It uses the same disclosure and datapoint structure as ESRS reporting, but focuses on scope and data availability rather than final report writing.

Live validation on 2026-05-06 created `ESRS Live Validation 2026-05-06 Gap Analysis` for year 2026 using **ESRS Simplified (Draft)**.

## User Roles And Permissions

ESRS module managers can create, update, delete, list, and view Gap Analysis reports. ESRS reporters can access Gap Analysis, view it, and update datapoints. Entity assignments still come from **Reporting structure**.

## Entry Points

Open **Modules** > **ESRS** > **Gap analysis** or use the ESRS side navigation item **Gap analysis**. The list screen shows existing Gap Analysis reports, reporting-period filters, ESRS version filters, and **New Gap analysis**.

## Main User Flow

1. Open **Gap analysis**.
2. Select **New Gap analysis**.
3. Enter a title.
4. Select the ESRS version.
5. Select the year of analysis.
6. Optionally link a Double Materiality report when the selected ESRS version supports it.
7. Open the report and work through **Determine scope** and **Setup data availability and collection**.

## System Behavior

Gap Analysis is stored through the ESRS disclosure-reporting backend with the `gapAnalysis` flag and a year. It has a shorter step flow than reporting: **Determine scope** and **Setup data availability and collection**. The live Simplified Draft Gap Analysis displayed the same draft-standard warning as ESRS reporting.

## Data Model

A Gap Analysis report stores name, year, ESRS version, optional Double Materiality report id, disclosure requirements, datapoint definitions, step status, page blockers, and availability/collection metadata.

## States And Statuses

The Gap Analysis list shows reports by year and ESRS version. Inside the report, **Determine scope** uses **Report on?** and **Do not report on** filters. The second step uses data availability and collection setup states.

## Validation And Error Handling

The create dialog requires a title, ESRS version, and year before **Create** is enabled. For the Simplified Draft version, the live creation dialog did not show the optional Double Materiality selector.

## Imports, Exports, And Integrations

Gap Analysis can be linked to Double Materiality where supported and can later be selected as import data when creating an ESRS reporting report.

## Notifications

Gap Analysis itself does not send global requests simply by being created. Notifications or request behavior depends on later collection setup and assignees.

## Edge Cases

Do not present Gap Analysis as legally required. It is a preparation and availability workflow. Do not assume all ESRS versions expose the same import options.

## Source Evidence

- [Conduct your gap analysis](../../99-source-freshdesk/content/esrs/gap-analysis/103000309506-conduct-your-gap-analysis.md)

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisReport.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis/GapAnalysisSelectList.tsx`
- `apps/frontend/src/components/Modals/NewGapAnalysisModal.tsx`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.controller.ts`
- `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.service.ts`
- `libs/model/src/esrs/esrs-gap-analysis-reporting.ts`

## Imported Freshdesk Content

### Conduct your gap analysis

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000309506-conduct-your-gap-analysis](https://daato.freshdesk.com/en/support/solutions/articles/103000309506-conduct-your-gap-analysis)

Once you have completed your Double Materiality Analysis, you will know which standards, disclosure requirements, and data points are relevant for your reporting. This is the ideal time to start the gap analysis.

> Video: [HeyGen video player](https://app.heygen.com/embeds/0cd1af40ae514bdca8c648f6c0504dd8)

The gap analysis helps you assess your comapany's readiness for ESRS reporting by comparing your current data availability with the ESRS requirements. Even though it is not legally required, it provides valuable insights and shows what information is already available, where gaps exist, who is responsible for which data, and which sources can potentially be used. The analysis thus helps you prepare the reporting process in a targeted manner and assess the level of compliance in a structured manner. The gap analysis can also be seamlessly integrated into the ESRS report, allowing all collected preparatory analyses to be used directly in the report.

Based on this assessment, you can identify data gaps and create action plans to collect missing data in a timely manner before you begin the actual reporting.

The EQS Sustainability Cockpit provides you with a clear overview of all relevant standards, disclosure requirements, and data points and supports you in systematically assessing your reporting readiness.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-001.png)

When creating a new gap analysis, you can select your materiality analysis created in the Sustainability Cockpit. This ensures that only the standards, disclosure requirements, and data points that have been classified as material will be considered.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-002.png)

Step 1: Determine Scope:

As soon as you open the gap analysis, you will be taken to the first step, "Determine Scope." Here you determine which disclosure requirements and data points are relevant for your reporting. If you have previously conducted a Double materiality Analysis and integrated it into the Gap Analysis, this step will be automatically pre-populated: Material disclosure requirements and data points are already activated, while non-material ones are deactivated. [This](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000339970-mapping-of-sustainability-topics-to-esrs-data-points.md) article explains how the topics of your materiality analysis are assigned to the specific data points.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-003.png)

In the "Report on?" column, you can see at a glance which content is included (green) or excluded (grey). Even if you have already integrated a Materiality Analysis and the scope has been automatically determined, we recommend reviewing all disclosure requirements and making individual adjustments as needed. You can flexibly adjust this selection at any time by toggling the switch for individual disclosure requirements or data points. If you have not integrated a Double Materiality Analysis, all disclosure requirements are activated by default. In this case, you manually specify what should be included in the report. You can apply phase-In provisions and specifically exclude Voluntary data points. Information on selecting disclosure requirements can be found in [this](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000183984-esrs-report-step-1-determine-the-scope.md) article.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-004.png)

With your selection, you already define the specific scope of the reporting and thus create the basis for the further reporting process. You can learn how to integrate the gap analysis into this process [here](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000333856-include-your-double-materiality-assessment-and-gap-analysis.md).

Step 2: Setup data availability and collection:

Once you have defined the scope of your report, you can check your data availability and prepare for data collection in the second step of the gap analysis.

To record the availability of individual data points, use the button in the corresponding column. At the disclosure level, you can then see what percentage of the corresponding data points are already available and where any gaps in data availability exist.

You can also organize data collection directly by assigning responsible persons and specifying the respective collection method. This step can also be part of your reporting process and incorporated into the final report. You can find out more about how to set up data collection efficiently in [this](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000316654-esrs-report-step-2-prepare-the-data-collection.md) article.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-005.png)

For each data point, you can use the pencil icon to add background information that will be displayed to all potential recipients of a data query, such as internal descriptions or information about the data source. [Here](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000317055-esrs-report-step-2-1-data-point-definitions.md) you can learn how to make the best use of it.

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-006.png)

![Image](../../99-source-freshdesk/assets/articles/103000309506/image-007.png)

**Can I still adjust my Double Materiality Analysis after I've already started the Gap analysis?**

Yes, it is possible to adjust your Double Materiality Analysis even after starting the Gap Analysis. Under "More Actions," you have the option to update or remove your imported Double Materiality Analysis, or select a different Materiality Analysis. Please note that updating or changing the Double Materiality will overwrite the recorded data point details and data collection methods.
