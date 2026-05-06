---
title: "Create Or Import Assessment"
module: "ESRS"
flow: "Double Materiality"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000269081-start-or-import-your-double-materiality-assessment.md"
---

# Create Or Import Assessment

## Purpose

It explains creating a DMA report or importing DMA/IRO data.

Live validation on 2026-05-06 created `ESRS Live Validation 2026-05-06 DMA` using **ESRS Simplified (Draft)** and opened the report dashboard. The visible steps were **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**. The first step displayed **Environmental**, **Social**, and **Governance** groups plus **Send Survey** and additional documentation upload controls.

## User Roles And Permissions

ESRS module managers can create and manage DMA reports. Access to the DMA area is controlled by ESRS module permissions. Stakeholder survey recipients can provide input through survey/request flows without becoming ESRS module managers.

## Entry Points

Open **Modules** > **ESRS** > **Double Materiality**, or use the ESRS side navigation item **Double Materiality**. The Double Materiality screen has **Reports** and **Stakeholder management** tabs.

## Main User Flow

1. Add stakeholders in **Stakeholder management** when surveys are needed.
2. Create or import a Double Materiality report.
3. Work through **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**.
4. Use **Send Survey** from the scoping step when stakeholder input is needed.
5. Review results and use the DMA outcome later when creating or updating an ESRS report.

## System Behavior

A DMA report stores its ESRS version, start and end dates, assessment reports, report steps, documentation uploads, and materiality lock state. The implementation supports custom sustainability matters, custom IROs, IRO import, stakeholder groups, survey requests, manual assessments, and result exports.

## Data Model

Important records are the DMA report, assessment report rows, ESG issue groups, IROs, stakeholder groups, stakeholders, surveys, survey requests, activities, and uploaded documentation.

## States And Statuses

DMA report steps use **not started**, **in progress**, and **complete**. The step identifiers in code are `scope`, `indentifyIROs`, `assetIROs`, and `report`; the user-facing labels are **Sustainability Matters**, **Identify IROs**, **Assess IROs**, and **Report**.

## Validation And Error Handling

DMA creation requires a report name and date range. Import requires assessment report data and may include IRO data. The backend rejects duplicate report names and invalid import data.

## Imports, Exports, And Integrations

DMA can be created from scratch, copied from a base report, imported with assessment/IRO data, exported, and used as source input for ESRS reporting or Gap Analysis where the selected ESRS version supports it.

## Notifications

Stakeholder surveys and IRO collaboration can notify selected recipients. These are distinct from ESRS reporting data requests.

## Edge Cases

Do not describe stakeholder surveys as the same thing as global **Requests**. They are related but have their own DMA survey model. The implementation step names contain historical spelling typos, but documentation should use the visible labels.

## Source Evidence

- [Start or import your Double Materiality Assessment!](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269081-start-or-import-your-double-materiality-assessment.md)

Validation evidence: Live UI validation on 2026-05-06 in `https://hop-ass.daato.io`: logged in as `daato_hop_ass@proton.me`; opened ESRS via visible module navigation and direct ESRS surfaces; created `ESRS Live Validation 2026-05-06 Report`, `ESRS Live Validation 2026-05-06 DMA`, `ESRS Live Validation 2026-05-06 Gap Analysis`, and `ESRS Live Validation Entity 2026-05-06`; checked **Reporting structure**, **Users**, and **Requests** tabs.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/index.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/MaterialityDashboard.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/ManageSustainabilityMatters.tsx`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/StakeHolderManagement.tsx`
- `apps/api/src/app/esrs/double-materiality/double-materiality.controller.ts`
- `apps/api/src/app/esrs/double-materiality/double-materiality.service.ts`
- `apps/api/src/app/esrs/double-materiality/double-materiality.schema.ts`
- `libs/model/src/esrs/double-materiality-report.ts`
- `libs/model/src/workflows/doubleMateriality.ts`

## Imported Freshdesk Content

### Start or import your Double Materiality Assessment!

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000269081-start-or-import-your-double-materiality-assessment-](https://daato.freshdesk.com/en/support/solutions/articles/103000269081-start-or-import-your-double-materiality-assessment-)

When creating a **Double Materiality Assessment (DMA)**, you have two options:

- Conduct the assessment entirely within the tool.
- Import results from a materiality assessment that was conducted externally.

**Conducting a Materiality Assessment in the Tool**

Once you have created your stakeholders and assigned them to the relevant sustainability topics, you can create your first Double Materiality Assessment.

To do so, click **Double Materiality Assessment** in the left menu and then select **New report**. Choose the year of the assessment and create the report.

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-001.png)

After the report has been created, click Open to begin the double materiality assessment.

Within this workflow you can, among other things:

- Narrow down sustainability topics
- Identify and assess IROs (Impacts, Risks, Opportunities)
- Involve stakeholders
- Determine the final materiality assessment

Further guidance can be found in this article about [the double materiality assessment process.](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md)

**Importing an External Materiality Assessment**

If you conducted your double materiality assessment outside of the Sustainability Cockpit, you can import the results and the related documentation directly.

To do so, go to the overview of materiality assessments, click **New report**, and then select **Import report**.

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-002.png)

This opens a side panel for the import.

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-003.png)

**Download and Complete the Template**

You can download an Excel template to enter the results of your materiality assessment and upload them afterwards.

The template includes the following columns, among others:

**Sheet 1 - Sustainability Matters:Standard**
List of standards with category (Environmental / Social / Governance), e.g. *Environmental: Climate*.

Additional options are available:

- Environmental: Company-specific
- Social: Company-specific
- Governance: Company-specific

**Sustainability topicImpact materiality**
Not material | Very low | Low | Medium | High | Very high

**Explanation of impact materialityFinancial materiality**
Not material | Very low | Low | Medium | High | Very high

**Explanation of financial materiality**

The template already contains all standard sustainability topics (the first two columns are pre-filled).

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-004.jpeg)

**Sheet 2/3/4 - IRO assessment:IRO identification and description**

- IRO name
- Description of the impact, risk, or opportunity
- Sustainability topic assignment
- Source (optional)

**IRO classification**

- Type: Impact | Risk | Opportunity
- For impacts: Positive or negative
- Actual or potential
- Time horizon
- For potential negative impacts: Human rights

**IRO assessment**

- Optional **manual assessment**, if you want to directly enter the evaluation result instead of using the tool’s calculation logic

**Notes on Completing the Template**

- **Use dropdown menus:**Please use only the provided dropdown options when selecting impact and financial materiality values. This ensures correct formatting.

- **Template language:**The template language corresponds to the language setting of your tool at the time of download.

- **Validation during upload:**When uploading the file, the spreadsheet will be automatically validated. If errors occur, the system will display the row numbers with validation issues. Once validation is successful, the file can be submitted.

**Upload Files and Additional Documentation**

In addition to the completed import template, you can upload **additional files in the same step**, for example:

- Background analyses
- Stakeholder feedback
- Presentations or internal documentation
- Methodological explanations

This allows you to store all relevant evidence and supporting documents together with the materiality assessment.

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-005.png)

**Important: Difference from the Regular Workflow**

The import function is intended to bring the results of an **already completed materiality assessment** into the tool so they can be used directly for reporting.

The standard DMA workflow in the tool is therefore **fully bypassed**. This means:

- Steps 1–3 (narrowing sustainability topics, identifying and assessing IROs, and stakeholder engagement) are not carried out.
- These steps appear as completed even if they contain no content.
- **Step 4** displays the imported results — specifically the materiality assessments and explanations for each sustainability topic based on the import template.

The workflow steps can still be opened later if you want to add additional information or documentation.

**Report Creation**

After uploading the completed template and any additional documents, a new Double Materiality Assessment will be created for the selected year.

The assessment includes:

- all sustainability topics according to their defined materiality
- company-specific topics included in the template
- all IROs with their description and assessment
- all uploaded documents and supporting evidence

After a successful import:

- a confirmation message **“Report successfully imported”** will appear
- the report overview will be updated
- uploaded documents will be available directly within the report

![Image](../../99-source-freshdesk/assets/articles/103000269081/image-006.png)

**Frequently Asked QuestionsCan I upload additional IROs in Step 2 after uploading the materiality assessment results as described above?**

Yes, this is possible. However, the materiality assessments for sustainability topics defined through the DMA import will remain unchanged and will not be overwritten by additional IRO uploads.
