---
title: "Double Materiality Flow Overview"
module: "ESRS"
flow: "Double Materiality"
status: code-and-live-partially-validated
source_count: 3
source_articles:
  - "docs/99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000304368-how-to-get-started-with-the-dma.md"
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md"
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000399605-double-materiality-assessment-under-the-esrs-simplified-draft.md"
---

# Double Materiality Flow Overview

## Purpose

It summarizes the live DMA workflow and the implementation-backed step model.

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

- [How to get started with the DMA](../../99-source-freshdesk/content/how-to-get-started/dma-and-esrs/103000304368-how-to-get-started-with-the-dma.md)
- [The Double Materiality Process on Daato](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md)
- [Double Materiality Assessment under the ESRS Simplified Draft](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000399605-double-materiality-assessment-under-the-esrs-simplified-draft.md)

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

### How to get started with the DMA

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000304368-how-to-get-started-with-the-dma](https://daato.freshdesk.com/en/support/solutions/articles/103000304368-how-to-get-started-with-the-dma)

Every company reporting in accordance with the CSRD must carry out a double materiality analysis (DMA) as a mandatory step in defining the scope of the report. The dual materiality analysis requires companies to assess sustainability aspects from two perspectives: how they affect the company's financial performance (financial materiality) and how the company's business activities impact the environment and society (impact materiality). This ensures a holistic assessment that covers the entire spectrum of a company's sustainability footprint. The result of the DMA is a list of sustainability topics and their associated materiality level, which then determines which disclosures and data points must be reported in accordance with the ESRS.

On Daato, the double materiality analysis takes place as part of the ESRS module. Here you can see how to get there:

> Video: [Video Player](https://videos.sproutvideo.com/embed/7091d3b61e13ecc7f9/f1f2b77a325f2a89)

Regarding the creation of the materiality analysis on Daato, there are two options: either you conduct it entirely using Daato, or you import results from an externally conducted materiality analysis.


#### **Importing External Materiality Analysis (Results):**

If you conducted a materiality analysis outside of Daato, you can import the results and the entire documentation as follows:

After clicking **New Report** in the materiality analysis view, select **Import Report**.

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-001.jpeg)


##### **Report Import Functionality:**

Selecting the **Import Report** option opens a sidebar.

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-002.jpeg)

Users can download a template with the following columns:

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-003.jpeg)

- **Standard:**List of standards with their category (Environmental/Social/Governance), e.g., Environmental: Climate. Additional options:- Environmental: Company-specific
  - Social: Company-specific
  - Governance: Company-specific
- **Sustainability Topic**
- **Impact Materiality:** Not material | Very low | Low | Medium | High | Very high
- **Explanation of Impact Materiality**
- **Financial Materiality:** Not material | Very low | Low | Medium | High | Very high
- **Explanation of Financial Materiality**

The template comes pre-filled with all standard sustainability topics (only the first two columns are filled).


##### **Language Support:**

If your tool's language is set to German, the template will be downloaded with all column names, choices, and pre-selected sustainability topics in German.


##### **Spreadsheet Validation:**

When uploading, the spreadsheet is validated. If rows contain errors, an error message will display the row numbers with validation issues. Upon successful validation, users can submit the file.


##### **Additional Documentation:**

Users can upload additional documents via the **Upload Documentation** field.


![Image](../../99-source-freshdesk/assets/articles/103000304368/image-004.png)


##### **Report Creation:**

Once the spreadsheet is completed, and both it and any additional documents are uploaded, a new materiality analysis will be created for the year specified in the year selection dropdown of the import template.

The materiality analysis includes:

- All sustainability topics marked as relevant in Step 1.
- Company-specific topics created by users and assigned to the correct category.
- No IROs.
- Assessments of sustainability topics overwritten based on spreadsheet values, as if manually entered via the existing drawer (table view in Step 4).
- All additional documents saved with the report.


##### **Post-Import Processing:**

After successfully processing the import:

- A success message will display: "Report successfully imported" (or translation).
- The report overview will be updated in the frontend.
- If additional documents are included, they will be added, and a **Download Documentation** option will appear in the **Download** dropdown menu in Step 4. The button label for **Download** will change to **Actions**.

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-005.jpeg)


#### **Completion:**

Once the report is created, all steps are completed.

**Process of double materiality analysis**

The ESRS and EFRAG DMA Implementation Guidance prescribe specific steps that need to be taken to determine impact and financial materiality. At Daato, we have integrated these steps into a simple workflow. First, relevant sustainability topics are identified. These are then assessed for their impact and financial materiality by documenting and evaluating impacts, risks and opportunities (IROs).

The process on Daato works as follows:

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-006.png)

You can see what this looks like on the software in the following video:

> Video: [Video Player](https://videos.sproutvideo.com/embed/4491d3b61e13eccbcd/a082a5ffab959d60)

**Involving stakeholders**

Before we dive into the different steps of the materiality analysis, you should create your stakeholders in Daato to involve them during the materiality analysis. Stakeholder engagement is highly recommended in the ESRS. It is crucial for accuracy and relevance when assessing impacts and financial materiality.

For the materiality of impacts, consulting directly affected stakeholders ensures that the real impacts on people and the environment are taken into account. This improves the accuracy of the assessment, verifies sustainability data and strengthens community trust. For financial materiality, engaging users of sustainability reports (investors and regulators) ensures compliance with regulations and alignment of sustainability practices with market expectations, which helps to manage risk and maintain competitiveness.

You can see how to create stakeholders in the software here:

> Video: [Video Player](https://videos.sproutvideo.com/embed/7991d3b61e13edc3f0/22281c4f5ff99fce)

In the following process steps, we will point out when which stakeholders need to be involved.

**Step 1: Determining relevant sustainability topics**

The starting point for the materiality assessment is to define the list of relevant sustainability topics for the double materiality analysis. To do this, you identify sustainability topics relevant to your company through research, reviewing competitors' sustainability reports or consulting widely recognised sustainability data providers or standard setters, such as [MSCI Materiality Maps](https://www.msci.com/our-solutions/esg-investing/esg-industry-materiality-map) or[SASB Materiality Finder](https://sasb.ifrs.org/standards/materiality-finder/). It is important that you consider all your own entities and locations as well as all relevant value chain partners, such as suppliers, consumers, etc.

To support reporting companies, the ESRS (ESRS 1 AR 16) propose a comprehensive list of potentially relevant sustainability topics:

**![Image](../../99-source-freshdesk/assets/articles/103000304368/image-007.png)**

The complete list is often referred to as the "long list" and serves as the starting point for the double materiality analysis. This list should now be supplemented by additional, company-specific sustainability topics, i.e. topics that are not yet on the list but are relevant for the reporting organisation. Subsequently, the topics that are not relevant to the reporting organisation can be excluded from the list, resulting in a shorter, so-called "medium list".

> Video: [Video Player](https://videos.sproutvideo.com/embed/1191d3b61e13ecca98/5578bdb6c4deebe4)

You can also involve relevant stakeholders in this step to provide support. This works via a survey function that allows stakeholders to rate the topics on a scale from very low to very high, while also suggesting topics to be excluded. They can also suggest further company-specific topics. You can see how this works here:

> Video: [Video Player](https://videos.sproutvideo.com/embed/0691d3b61e13edc08f/6b438e8cba106553)

> Video: [Video Player](https://videos.sproutvideo.com/embed/d391d3b61e13edc15a/824c786ea6e6b43c)

> Video: [Video Player](https://videos.sproutvideo.com/embed/7091d3b61e13edc6f9/93bd5e271ab7a0ef)

Stakeholders you should involve are as follows:

Internal:

Own workforce: Provides insights into social factors such as working conditions, equal treatment, opportunities and sustainability issues.

External:

Workers in the value chain: Help define environmental and social issues along the value chain, such as material waste, emissions, child labour and forced labour.

Business partners: Suppliers, distributors and partners provide information on sustainability goals and challenges.

NGOs: Provide expertise on environmental and social issues that are important to the organisation.

Affected communities: Share concerns and priorities related to sustainability issues.

Consumers/end users: Provide feedback on packaging, sustainable products and company practices.

**Step 2: Identify IROs**

Based on the medium list, impacts, risks and opportunities (IROs) are now identified and assigned to each of the topics. This is the starting point for assessing the impact (inside-out perspective) and financial materiality (outside-in perspective) of the sustainability topics from the previous step.

When identifying the IROs, their names and descriptions should be as precise as possible so that all stakeholders involved understand the full scope and consequences and can apply the same considerations to the assessment.

For example, instead of just listing the impact "Contribution to global warming", a company should be more specific and document the impact as "Contribution to global warming from CO2 emissions from steel production in the upstream value chain".

This is how the [process](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic.md)works on Daato:

> Video: [Video Player](https://videos.sproutvideo.com/embed/4d91d3b61e13edc7c4/f0a8732242d0fea5)

A list of generally relevant IROs is automatically suggested on Daato. These serve as a starting point, but must be adapted to the context of the reporting company.

> Video: [Video Player](https://videos.sproutvideo.com/embed/ea91d3b61e13ecc563/0a4ab3e9071eab5f)

Stakeholders you should involve are as follows:

Internal:

Own employees: Provides information about internal processes and their impact on society and the environment.

External:

Trade unions & social partners: Provide insights into labour-related opportunities and risks.

Investors: Provide feedback on ESG issues that are critical to long-term growth.

Business partners: Help to understand opportunities and risks along the value chain.

**Step 3: Evaluate IROs**

Before you start the materiality analysis of IROs, it is necessary to specify their type by providing more details on each of them. Here you can see what should be specified:

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-008.png)

This is followed by the centrepiece of the DMA, namely the [materiality analysis of each IRO](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295596-assess-each-impact-risk-and-opportunity.md). To perform this analysis, specific information must be provided for each IRO and a materiality level is calculated.

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-009.png)

To carry out this assessment pragmatically using the software, open an IRO, specify further details about the type of IRO and then answer the assessment questions. You can see how this works in the following video:

> Video: [Video Player](https://videos.sproutvideo.com/embed/a791d3b61e13ecc42e/8ed313a0059e57fa)

If you are collaborating with colleagues on the assessment of IROs, Daato also offers the option of storing definitions for all users involved. This is done via the settings. For example, the assessment of financial materiality in particular, i.e. risks and opportunities, should be based on the company's internal risk management processes. So if certain sales thresholds are used as the basis for risk levels, these should also serve as the basis for assessing the expected financial impact. The following video shows you how to set up the definitions:

> Video: [Video Player](https://videos.sproutvideo.com/embed/4d91d3b61e13ecc6c4/2b55ef3226268258)

**Step 4: Analysing the results**

The end result of the double materiality analysis is a "short list" of sustainability topics that are considered material to your organisation, along with their associated materiality level. These are used to define the scope of ESRS reporting, but are also very useful to guide sustainability departments and help them determine a sustainability strategy.

After completing the assessment of all IROs, the materiality calculation runs automatically. To analyse the results, you can now jump to the last step "Report". There you can see the material sustainability topics and relevant IROs [in various view options](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269160-understand-your-double-materiality-assessment-results.md). You can see what this looks like in the following video:

> Video: [Video Player](https://videos.sproutvideo.com/embed/0691d3b61e13ecc18f/5141298eb21c66d9)

You can also use the settings to define threshold values for materiality. These then define which topics are included in your ESRS report and determine which disclosure requirements and data points must be reported.

At the same time, you have the option of manually adjusting the materiality level of the sustainability topics. As you can see in the video, open the topics in the table and use the action menu to adjust the level of impact or financial materiality and leave a justification. This may be necessary if you have more information than our software because you may have consulted stakeholders outside the tool.

**Consolidation in the context of the dual materiality analysis**

The EFRAG Implementation Guidance on dual materiality analysis suggests that an organisation operating in different sectors must assess which impacts, risks and opportunities (IROs) are most material to the group as a whole, including all subsidiaries, sites, etc. However, neither the ESRS nor the guidance provide a standardised process for this, as different companies have different needs, but suggest two approaches.

This is how it works:

- Role of the parent company: The parent company assesses the material impacts, risks and opportunities for the entire group, regardless of its structure.
- Approaches:- Top-down: the parent company assesses the entire group and consults the subsidiaries on specific issues.
  - Bottom-up: Each subsidiary assesses its own impact and the results are summarised at Group level.
- Consistency and trade-offs: The parent company must balance different severity levels of impacts (e.g. a high severity issue from a small revenue source vs. a medium severity issue from a large revenue source). It must ensure consistent methodologies and thresholds across the group.
- Sector and location considerations: The company should consider common IROs for its sectors and locations and use sector standards to identify and assess these factors.

In summary, the parent company conducts a materiality analysis for the group, using either a top-down or bottom-up approach, ensures consistency and considers specific sector and location impacts.

To find the right approach for your organisation, Daato suggests first asking yourself the question: "Do we have business activities in our group that are very different from each other, e.g. are different subsidiaries or business units operating in completely different sectors?"

- If the answer is no, the simplest approach is to perform a "top-down" double materiality analysis, taking into account the opinions of the subsidiaries where helpful.
- If the answer is yes, the simplest approach is to perform separate dual materiality analyses for the different subsidiaries or business units and then aggregate the results.

In the latter case, bear in mind that the scope of the ESRS report, e.g. the relevant disclosure requirements and data points, can be very comprehensive - but not all of them are reportable for all subsidiaries. If certain topics are only material for certain subsidiaries or business units, data on these topics can only be reported by these subsidiaries or business units.

**Documentation for audit purposes**

An important consideration guiding the entire DMA process: proper documentation. This is an essential element to ensure audit readiness. Here is an overview of the relevant documentation to be presented:

![Image](../../99-source-freshdesk/assets/articles/103000304368/image-010.png)

Daato automatically documents the items marked with the blue tick and the Process & Methodology documentation is available to share with the auditors.

### The Double Materiality Process on Daato

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000280751-the-double-materiality-process-on-daato](https://daato.freshdesk.com/en/support/solutions/articles/103000280751-the-double-materiality-process-on-daato)

The double materiality assessment process on Daato is based on the ESRS and EFRAG's Implementation Guidance for the Double Materiality assessment. The aim is for companies to be able to assess key topics based on impacts, risks and opportunities and also to survey internal and external stakeholders. The basis is the list of essential topics from ESRS AR 16, but companies can add other company-specific topics. The process leads to a holistic overview of all possible impacts of the company on the environment (inside-out perspective) and of the environment on the company (outside-in perspective).


```
This article is based on the ESRS Delegated Act 2023. Differences related to the Simplified ESRS Draft are highlighted throughout this article in notes.
```

> Video: [HeyGen video player](https://app.heygen.com/embeds/4de8eb740cf64698870b707f261c9f60)


> Video: [HeyGen video player](https://app.heygen.com/embeds/dc982dc00c314479a86952937654e414)


## **Step 1: Definition and weighting of relevant stakeholders**

Consultation with stakeholders as part of the materiality analysis under the ESRS is essential to gain a thorough understanding of a company's real and potential impact on people and the environment. It makes it possible to capture and demonstrate the relevance and urgency of sustainability matters from the perspective of those affected. This process promotes transparency and helps continuously improve the company's sustainability strategies and goals by ensuring that stakeholder voices are heard and taken into account. Inclusion of stakeholders is not only central to identifying and assessing impacts, but also supports the credibility and acceptance of sustainability reporting.

![Image](../../99-source-freshdesk/assets/articles/103000280751/image-001.png)

Daato offers the option of storing internal and external stakeholder groups and individual stakeholders in the tool and assigning them specific sustainability matters and a corresponding weighting. It can also be documented which organization the stakeholders belong to and what relationship they have to the company. All stored stakeholders and groups can then be included in surveys and used to evaluate sustainability matters and impacts, risks and opportunities.

![Image](../../99-source-freshdesk/assets/articles/103000280751/image-002.png)


## **Step 2: From the long list to the medium list - selecting relevant topics**

The starting point for the materiality assessment is to define the list of relevant sustainability matters to consider in the double materiality assessment. On Daato, this step is completed in the “Scope” step. By default, Daato displays the list of sustainability topics from ESRS 1 AR 16, categorized within the *Environmental*, *Social*and *Governance*categories and ESRS standards. The user can then mark matters as not relevant using the toggle, leaving a justification. At the same time, company or industry-specific topics can be added.


```
Sustainability matters under the Simplified ESRS Draft follow ESRS 1 Appendix A. Compared to the ESRS Delegated Act 2023, some topics are merged and the overall structure is simplified. Detailed information on the DWA within the framework of the Simplified Draft can be found in this article.
```


## **Step 3:****Determining relevant Impacts, Risks and Opportunities**

The remaining sustainability matters are then individually assessed and prioritized according to the principle of double materiality from both the perspective of “impact materiality” (inside-out perspective) and from the perspective of “financial materiality” (outside-in perspective).

On **Daato**, the evaluation takes place in two steps:

Firstly, relevant impacts, risks and opportunities (IROs) are assigned to the matters that were determined before. Daato provides a suggestion of IROs to be reviewed and complemented by the user.

Secondly, the IROs are evaluated according to the following scoring logic:

![Image](../../99-source-freshdesk/assets/articles/103000280751/image-003.png)


### **Impact Materiality:**

When assessing an impact, such as CO2 emissions resulting from resource extraction in the upstream value chain, various details must be specified, such as where this impact is caused (e.g., by the entire company, individual organizational units such as single subsidiaries, or parts of the supply chain), whether it is a positive or negative impact, whether it is an actual or potential impact, whether the impact is associated with human rights violations, and the timeframe.

Based on these details, an evaluation of the scale, scope, irreversibility, and-if applicable-likelihood of occurrence is conducted by the user. Based on the information provided, Daato calculates the materiality level of the impact.


```
Under the Simplified ESRS Draft, individual severity criteria (e.g. scale, scope, irremediability) can independently determine materiality and do not all need to be assessed together. The approach described here follows the ESRS Delegated Act 2023
```


```
Assessing time horizons for impacts, risks, and opportunities is optional under the Simplified ESRS Draft.
```

The calculation works as follows:

*Actual Positive Impact*

The materiality of an actual impact is simultaneously its severity. For an actual positive impact, this consists of:

- Scale
- Scope

The calculation works as follows:

Materiality (= Severity) = (Scale + Scope) / 2

The underlying evaluation criteria are as follows:


| **Scale** | **Scope** | **Scoring** |
| --- | --- | --- |
| Absolute | Global | 5 |
| High | Widespread | 4 |
| Medium | Moderate | 3 |
| Low | Concentrated | 2 |
| Minimal | Limited | 1 |

*Actual Negative Impact*

The materiality of an actual impact is also its severity. This consists of the following for an actual negative impact:

- Scope
- Scale
- Irreversibility

The formula for calculating the severity and thus the materiality of an actual negative impact is:

Severity = (Scale + Scope + Irreversibility) / 3

The underlying evaluation criteria are as follows:


| **Scale** | **Scope** | **Irremediability** | **Scoring** |
| --- | --- | --- | --- |
| Absolute | Global | Irreversible | 5 |
| High | Widespread | Very hard to remedy | 4 |
| Medium | Moderate | Hard to remedy | 3 |
| Low | Concentrated | Remedy with effort | 2 |
| Minimal | Limited | Easily remedied | 1 |

*Potential Positive Impact*

The materiality of a potential impact is supplemented by its likelihood (likelihood). Likelihood and severity are weighted equally.

The severity of a potential positive impact consists of:

- Scale
- Scope

Severity = (Scale + Scope) / 2

The materiality of a potential positive impact is then calculated as follows:

Materiality = (Likelihood + Severity) / 2

The underlying evaluation criteria are as follows:


| **Scale** | **Scope** | **Likelihood** | **Scoring** |
| --- | --- | --- | --- |
| Absolute | Global | Highly likely | 5 |
| High | Widespread | Likely | 4 |
| Medium | Moderate | Possible | 3 |
| Low | Concentrated | Unlikely | 2 |
| Minimal | Limited | Very unlikely | 1 |

*Potential negative impact*

The materiality of a potential impact is supplemented by its likelihood (likelihood). Likelihood and severity are weighted equally.

The severity of a potential negative impact consists of:

- Scale
- Scope
- Irreversibility

Severity = (Scale + Scope + Irreversibility) / 3

The materiality of a potential negative impact is then calculated as follows:

Materiality = (Likelihood + Severity) / 2

If it is a potential negative impact related to human rights, likelihood has less relevance. Daato uses a weighting of 2:1, thus:

Materiality = (Likelihood + Severity*2) / 2

The underlying evaluation criteria are as follows:


| **Scale** | **Scope** | **Irremediability** | **Likelihood** | **Scoring** |
| --- | --- | --- | --- | --- |
| Absolute | Global | Irreversible | Highly likely | 5 |
| High | Widespread | Very hard to remedy | Likely | 4 |
| Medium | Moderate | Hard to remedy | Possible | 3 |
| Low | Concentrated | Remedy with effort | Unlikely | 2 |
| Minimal | Limited | Easily remedied | Very unlikely | 1 |

*The following questionnaire is used to evaluate the Impacts:*

1. Name for the impact you have identified.
2. Please describe the impact and explain how it is connected to your strategy and business model, your company's activities, your business relationships and stakeholders.
3. Is this a direct impact of the company or any of its subsidiaries or an impact in the value chain? (Select multiple)1. Company
   2. One or more of its subsidiaries
   3. Value Chain
4. Depending on answer 1. If company – go on with flow
   2. If one or more of its subsidiaries -> Please select which subsidiaries.
   3. If value chain – Please select which part of the value chain: Upstream or Downstream.
5. When needed for a proper understanding of the identified impact, please specify whether it is linked to specific: 1. Countries, when there are significant variations of material impact across countries and when presenting the information at a higher level of aggregation would obscure material information about impacts;
   2. By significant site or by significant asset, when material impacts are highly dependent on a specific location or asset.
6. Have affected stakeholders or their representatives (such as employees or trade unions), along with users of sustainability reporting and other experts, been engaged to identify and assess the material impact, and to provide inputs or feedback on your company's conclusions regarding the identified material impact, and if so, how?
7. Is this a human-rights related impact or not?
8. Is the impact negative or positive?
9. Is it an actual or potential impact?
10. Timeframe.
11. Scale. 1. What is the scale of the identified impact?
   2. Please provide your justification of this choice.
12. Scope. 1. What is the scope of the identified impact?
   2. Please provide your justification of this choice.
13. Irremediability. 1. To what scale is it possible to return those affected / the environment to a situation that is at least equivalent to the situation before the impact?
   2. Please provide your justification of this choice.
14. Likelihood of the impact. 1. How likely is it that the impact will occur?
   2. Please provide your justification of this choice.


#### Overall Calculation of the Materiality of the Sustainability Aspect:

The degree of materiality of the entire topic based on the added impacts is calculated as follows: If at least one impact is very high, then the materiality of the topic is very high. If at least one impact is high and no risk/chance is very high, then the materiality of the topic is high. If at least one impact is moderate and no impact is very high or high, the materiality of the topic is medium. If at least one impact is low and no impact is very high, high, or medium, then the materiality of the topic is low. If all impacts are very low, the materiality of the topic is very low.


### **Financial Materiality:**

When adding a risk or opportunity, such as higher costs due to CO2 pricing, various details must be provided, such as the likelihood of likelihoof and the size of anticipated financial effect. Based on the information provided, Daato calculates the materiality of the risk or opportunity.

*Risk / Opportunity*

The assessment of severity and thus the degree of materiality of a risk or opportunity results from the addition of the evaluations of likelihood and financial impact, divided by 2.

In this case, the calculation of materiality is:

Materiality = (Likelihood + Size of anticipated financial effect) / 2

The underlying evaluation criteria are as follows:


| **Likelihood** | **S****ize of anticipated financial effect** | **Scoring** |
| --- | --- | --- |
| Highly likely | Very high | 5 |
| Likely | High | 4 |
| Possible | Medium | 3 |
| Unlikely | Low | 2 |
| Very unlikely | Very low | 1 |

*The following questionnaire is used to evaluate the Risks / Opportunities:*

1. Name for the risk / opportunity you have identified.
2. Is this a risk or an opportunity?
3. Describe the risk / opportunity and explain how it have an influence on your company’s business model, strategy, cash flows, financial performance, financial position and its access to finance and its cost of capital.
4. When needed for a proper understanding of the risk / opportunity, please specify whether it is linked to specific: - Countries, when there are significant variations of material risks and opportunities across countries and when presenting the information at a higher level of aggregation would obscure material information about impacts;
   - By significant site or by significant asset, when material risks and opportunities are highly dependent on a specific location or asset.
5. Is the defined risk linked to a previously identified impact or dependency?
6. Timeframe.
7. Likelihood of occurrence. - What is the likelihood of occurrence of the risk / opportunity?
   - Please provide your justification of this choice.
8. Size of the anticipated financial effects. - What is the size of the anticipated financial effects of the identified risk / opportunity?
   - Please provide your justification of this choice.


#### Overall Calculation of the Financial Materiality of the Sustainability Aspect:

The degree of materiality of the topic based on the added risks and opportunities is calculated as follows:

If at least one risk/opportunity is very high, then the materiality of the topic is very high. If at least one risk/opportunity is high and no risk/opportunity is very high, then the materiality of the topic is high. If at least one risk/opportunity is moderate and no risk/opportunity is very high and no risk/opportunity is high, then the materiality of the topic is medium. If at least one risk/opportunity is low and no risk/opportunity is very high and no risk/opportunity is high or medium, then the materiality of the topic is low. If all risks/opportunities are very low, the materiality of the topic is very low.


## **Step 4: Definition of the Materiality Threshold and Visualization of Results**

In the final step, the results of the assessments are presented in various forms, such as a matrix or an IRO table. Here, the results can also be adjusted again, for example, if justified changes are agreed upon after review of the results at the management level. This is documented for audit purposes.

After setting a company-specific materiality threshold, the result of the materiality analysis is the list of "material topics," commonly referred to as the "short list." This forms the basis for determining the data points to be reported according to the topic-related ESRS.

![Image](../../99-source-freshdesk/assets/articles/103000280751/image-004.png)

**Who is the report on the Double Materiality Analysis relevant for, and how can it be used?**

The report can be used both for audit purposes and internal documentation. It is particularly relevant for:

- **Auditors and examiners** assessing compliance with regulatory requirements.
- **Companies and sustainability officers** seeking to ensure transparency on key sustainability topics.
- **Investors and stakeholders** aiming to better understand a company's sustainability-related risks and opportunities.
- **Internal departments** such as compliance, strategy, or sustainability, utilizing the analysis for strategic decision-making.

**How is rounding done in the IRO assessment?**
The assessment is always rounded down. A value of 4.50 is rounded down, while any value from 4.51 and above is rounded up.

### Double Materiality Assessment under the ESRS Simplified Draft

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000399605-double-materiality-assessment-under-the-esrs-simplified-draft](https://daato.freshdesk.com/en/support/solutions/articles/103000399605-double-materiality-assessment-under-the-esrs-simplified-draft)

The **ESRS Simplified Draft** was published by EFRAG as part of the Omnibus initiative. The aim of this draft is to significantly simplify the existing ESRS requirements and make them more practical for companies.

As part of this draft, changes have also been made to the methodology of the **Double Materiality Assessment (DMA)**. These affect both the structure of sustainability matters as well as the assessment logic and the overall analytical approach. This article explains the key changes and their impact on conducting the DMA in the Sustainability Cockpit.


```
Important: The ESRS Simplified Draft is currently still in draft status. Further changes to its structure and methodology are possible.
```


## **Overview: What is changing?**

Compared to the ESRS Delegated Act 2023, the DMA under the Simplified Draft is:

- **less granular**
- **methodologically simplified**
- **more strategically oriented**

The main changes relate to:

- the structure of sustainability matters
- the assessment of impacts (severity)
- the handling of time horizons
- the methodological approach (top-down vs. bottom-up)


## **1. Sustainability matters: Simplified structure**

The sustainability matters under the Simplified Draft are based on **ESRS 1 Appendix A**.

Compared to the Delegated Act:

- sub-sub-topics have been removed
- several topics have been merged
- overall complexity has been reduced


### Examples:

Detailed sub-topics such as
“Working conditions – adequate wages” or “work-life balance” are no longer assessed separately.

Social topics in particular have been significantly consolidated.


## ![Image](../../99-source-freshdesk/assets/articles/103000399605/image-001.png)


## **2. Simplified assessment of severity**

A key change concerns the assessment of impacts. Previously, this was based on the criteria **scale, scope and irremediability** – all three had to be assessed together.

Under the Simplified Draft:**Each criterion can independently determine materiality.**

From a logic perspective, this means: Materiality can already be triggered if **a single criterion exceeds the defined threshold**


## **3. Time horizons become optional**

Previously, specifying time horizons (short-, medium-, long-term) was a mandatory part of identifying an IRO.

Under the Simplified Draft: The time dimension is **optional.**It is only required if relevant for the assessment.

Impact in the tool: IROs can be created **without assigning a time horizon**


## **4. Shift towards a stronger top-down approach**

The Simplified Draft introduces an important conceptual shift in how the DMA can be conducted. In addition to the traditional bottom-up approach, a **top-down approach** is now explicitly supported and strengthened.

Under the top-down approach, materiality is **not primarily derived from individual IROs**, but instead assessed at the level of sustainability matters.

This involves analysing overarching factors such as:

- the company’s business model
- its strategic direction
- relevant sectors
- geographic areas of operation
- the structure of the value chain

Based on this analysis, companies can already form a well-founded view of which sustainability matters are likely to be material.

A combination with the bottom-up approach remains possible.

| Top-down | Bottom-up |
| --- | --- |
| Starts at topic level | Starts with individual IROs |
| Strategic perspective | Detailed assessment |
| Faster overview | Higher level of detail |


## **What do these changes mean for conducting the DMA?**

Overall, the Simplified ESRS Draft leads to a noticeable streamlining of the Double Materiality Assessment – not only in individual methodological aspects, but across the entire process.

Where the previous approach was strongly focused on identifying and assessing as many individual IROs as possible in detail, the new approach enables a **more targeted and pragmatic execution**. The emphasis shifts towards efficiently identifying and prioritising relevant issues, rather than ensuring maximum granularity across all potential topics.

At the same time, the **assessment itself becomes more flexible**. Companies can rely more on well-founded expert judgement without necessarily having to perform detailed quantitative analyses for every aspect. This is particularly beneficial in early stages of the assessment or where data availability is limited.

Finally, the DMA becomes more closely aligned with the actual business context. The focus is on those topics that arise from the company’s business model, activities and operating environment, and that may lead to significant impacts or financial risks and opportunities.

In practice, this means a more focused, efficient and business-oriented DMA that concentrates on what truly matters.
