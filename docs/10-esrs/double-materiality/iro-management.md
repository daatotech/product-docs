---
title: "IRO Management"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic.md"
---

# IRO Management

## Purpose

It explains adding, editing, and managing IROs for material topics.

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

- [Add the impacts, risks and opportunities relevant for each material topic](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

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

### Add the impacts, risks and opportunities relevant for each material topic

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic](https://daato.freshdesk.com/en/support/solutions/articles/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic)

Once you are done with the first step of selecting the sustainability matters that are to be assessed in your double materiality assessment, the second step is to identify impacts, risks and opportunities (IROs) for each of these matters.

> Video: [HeyGen video player](https://app.heygen.com/embeds/51d06bb8854c4548b65d5dd81299e878)

In step 2, you will find the same category breakdown of E, S and G topics. But once you go in each, it will not be to include or exclude sustainability matters but to add IROs to the ones previously selected. You will already see some IROs added to each sustainability matter. Feel free to make them your own, use them as examples for new ones, and/or remove them from your report if they are not relevant (click on °°° and “delete”)


```
Impacts refer to your organization’s actions that may affect society and the environment, positively or negatively. They directly define the impact materiality (inside-out perspective) of its associated sustainability matter.
```


```
Risks and opportunities refer to externalities that may affect your organization, respectively negatively and positively. They both define the financial materiality (outside-in perspective) of its associated sustainability matter.
```

Add your own IROs by clicking on “Add impact”, “Add risk” or “Add opportunity” in the last line. A window will appear in which you can enter the title, description and source before confirming the addition. When determining relevant IROs, please note that impacts and risks can also result from measures that have been agreed to deal with other IROs.

![Image](../../99-source-freshdesk/assets/articles/103000295593/image-001.png)

![Image](../../99-source-freshdesk/assets/articles/103000295593/image-002.jpeg)

**Benefit from our sector-specific IRO suggestions or import your own IROs**

On Daato, you can also make use of our IRO suggestions or import your own IROs. [Here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000316663-upload-iros-into-the-dm-process.md) is how it works.

**Involve stakeholders**

You can also engage your stakeholders in this step by conducting a survey and asking stakeholders to add new IROs or define the relevance of each impact, risk or opportunity that was previously added from very low to very high. There is a more detailed explanation of how this works [here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment.md).

Click on “Send survey” at the bottom of the screen to start the survey. You then have the option to select which stakeholder to include and specify the due date of your request.

![Image](../../99-source-freshdesk/assets/articles/103000295593/image-003.png)

This is the screen that a stakeholder whose input is relevant for the *Own workforce ESRS standard* would see:

![Image](../../99-source-freshdesk/assets/articles/103000295593/image-004.png)

Once you are done with adding all your IROs, carry on to the assessment of each of them in step 2 by clicking on “complete step” in the top banner.

**Assistance with the identification of IROs**

The following questions can be helpful in identifying IROs:

- Can our products, services or processes cause harm to people or the environment, or have they caused harm in the past?
- Can our products, services or processes benefit people or the environment or have they done so in the past?
- What natural, human or social resources are we dependent on (e.g. raw materials, qualified employees, relationships with companies, institutions, representatives of society)?
- Are there any events that could lead to us no longer being able to procure these resources at an appropriate price and quality, or at all?
- Have there been any environmental, social or governance events in the past that have had a short, medium or long-term impact on the company (e.g. financial position, liquidity, cash flows, access to finance, cost of capital, financial performance)?
- Will there be such events in the future?

**Notes on the identification of IROs:**

When identifying IROs, the reporting boundaries with regard to the scope of consolidation must be observed.

When identifying IROs, the entire value chain must be covered. It is therefore advisable to assign the IROs to the stages of the value chain during identification, e.g. according to business operations, upstream value chain and downstream value chain.

- Formulating IROs:- The conclusion of the material topics for the sustainability report is based on the identified IROs. The more precisely the IROs are formulated, the easier and more reliable their subsequent assessment and evaluation will be. The following four criteria can be considered when formulating IROs:

- Unambiguous:- The impact, risk or opportunity should be formulated in such a way that the nature of the IRO is clearly recognizable. This means that the positive or negative impact on people and the environment or the positive or negative financial impact on the company should be clear from the wording.
  - Example of a risk in the ESRS topic E1 Climate change, adaptation to climate change:
  - “Financial risk as working hours have to be changed or shortened due to extreme weather conditions (heat, heavy rain, etc.), jeopardizing the smooth running of work processes.”

- Differentiated:- The impact, risk or opportunity must be formulated in such a way that the relationship to the (sub)topic or company-specific topic is recognizable and distinguishable. The following applies: Only one (sub)topic or company-specific topic per impact, opportunity or risk.
  - Example of a potential negative impact in ESRS topic E4 Biodiversity and ecosystems, impacts on the extent and condition of ecosystems:
  - “Raw material extraction and land consumption/sealing can weaken or destroy ecosystems.”

- Comprehensible:- The impact, risk or opportunity should be formulated in an understandable way so that it is comprehensible to all persons involved in the materiality analysis, especially auditors and stakeholders. Abbreviations and technical jargon should be avoided.
  - Example of an actual positive impact in ESRS topic E3 Water and marine resources, water, water consumption:
  - “The use of service water and rainwater contributes to the conservation of water as a resource.”

- Assessable:- The wording should be as specific and detailed as possible so that the impact, risk or opportunity can be assessed in the next step (for information on the IRO assessment, see the quick guide to conducting a materiality analysis in accordance with ESRS step 6).
  - Example of a risk in ESRS topic E1 Climate change, climate protection:
  - “Political decisions due to climate change are tightening regulatory requirements for companies. This is accompanied by rising costs that must be incurred in order to meet the new requirements (transition risk).”

*Extra notes:*

- Measures established to reduce a negative impact are not positive impacts.
- Compliance with laws or regulations is not a positive impact.
- No keywords: A keyword is neither clear nor differentiated, assessable or comprehensible.

**![Image](../../99-source-freshdesk/assets/articles/103000295593/image-005.png)Why do I need to determine at this step whether it is a potential or actual impact, a positive or negative impact, and the applicable timeframe for the IRO?**
IROs should be described clearly, in detail, and in a way that is easy to understand. For example, if similar impacts occur in different timeframes, it is advisable to create them as separate impacts, even though multiple selections are possible. The same applies to determining whether an impact is positive or negative, or actual or potential.

**Why aren’t the IROs translated into other languages?**

Content entered by the customer or uploaded via templates – and generally all data entered into text fields on Daato – cannot be translated. We can only translate content that is not in text fields.

**How should I handle IROs that cover multiple sustainability topics?**

In this case, it is necessary to enter the same IRO multiple times under all relevant sustainability topics to ensure that all relevant topics are considered.  An IRO should always be clearly described, with a unambiguous relationship to the (sub)topic, to ensure that all topics are properly represented. If this is not done, the result of the materiality analysis could be distorted, as important topics may not be properly captured. Additionally, the assignment of topics in the automatic selection of relevant datapoints ([mapping](../../99-source-freshdesk/content/esrs/esrs-data-collection-and-reporting/103000333856-include-your-double-materiality-assessment-and-gap-analysis.md)) in the reporting after the inclusion of the DMA could be affected.
