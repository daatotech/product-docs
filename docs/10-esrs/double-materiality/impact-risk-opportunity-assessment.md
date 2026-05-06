---
title: "Impact Risk Opportunity Assessment"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000295596-assess-each-impact-risk-and-opportunity.md"
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000315780-step-by-step-how-to-create-an-impact-and-evaluate-it-s-materiality.md"
---

# Impact Risk Opportunity Assessment

## Purpose

It explains assessment of impacts, risks, and opportunities after IRO identification.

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

- [Assess each impact, risk and opportunity](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295596-assess-each-impact-risk-and-opportunity.md)
- [Step-by-Step: How to Create an Impact and Evaluate it's Materiality](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000315780-step-by-step-how-to-create-an-impact-and-evaluate-it-s-materiality.md)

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

### Assess each impact, risk and opportunity

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000295596-assess-each-impact-risk-and-opportunity](https://daato.freshdesk.com/en/support/solutions/articles/103000295596-assess-each-impact-risk-and-opportunity)

Once you[have added all your impacts, risks and opportunities](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000295593-add-the-impacts-risks-and-opportunities-relevant-for-each-material-topic.md), it is time to assess them.

> Video: [HeyGen video player](https://app.heygen.com/embeds/7e407921013642cdaca5e687a53ff993)

You will once again find the same structure, with your three E, S and G categories, with a report on how far are we with completing all your IROs assessment. Click on “Assess IROs” to access the list you had previously built.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-001.png)

Once in the category, you have access to the same dropdown per ESRS standards and sustainability matters. Access the assessment of each impact, risk or opportunity by clicking on “Assess”.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-002.png)

For each impact, risk or opportunity, there is a questionnaire with this assessment scheme that you can fill in to provide details about the type of impact, risk or opportunity and then use a structured methodology to assess the materiality of the respective IRO. You can also enter explanations and upload documents to support the assessment.

The impact assessment takes into account the extent, scope, irreversibility and, if applicable, the probability of occurrence. Based on the information provided, Daato calculates the materiality level of the impact.

When assessing risks and opportunities, the probability of occurrence and the extent of the expected financial impact are taken into account. Based on the information provided, Daato calculates the materiality level of the risk or opportunity.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-003.png)

Once your questions are filled out, you will get your results on the top right.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-004.png)

You are now ready to go ahead with the other IROs from the list!

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-005.png)

**Involving Stakeholders**

You can also seek support and involve your stakeholders when evaluating the IROs. Unlike the previous steps, this is not done through a survey, but rather via the "Collaboration" feature in Daato. To do this, click on "Evaluate" next to one of the IROs and then on "Start Collaboration." To get this started, you need to complete the answers in step 1 of the assessment, including whether the impact is positive or negative, potential or actual, etc. Only then can the collaboration begin.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-006.png)

You can now involve relevant stakeholders to assist you in this evaluation, leave a message, give the query a title, and set a deadline.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-007.png)

The recipients can then add their responses to all evaluation criteria, which you will see under each respective entry.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-008.png)

Afterward, you can decide which stakeholder inputs you want to include in your final evaluation.

**Assess IROs manually**

If you have already conducted a materiality analysis outside of Daato and want to import IROs or evaluate them manually without going through Daato's questionnaire, you can do this as follows:

Select the IRO by clicking on the box in front of the IRO and then click on "Edit Evaluation Manually."

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-009.png)

Adjust the materiality rating of the IRO, leave a justification, and upload documents.

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-010.png)

**Frequently Asked QuestionsWhich questions are assigned to stakeholders when I choose collaboration at the overall page level?**
Stakeholders receive all questions for response except for the IRO details already answered in Step 2—specifically, whether the impact is positive or negative, whether it is potential or actual, and the timeframe of the IRO. However, additional input on the timeframe can still be collected.

**Why are stakeholder responses in Step 3 of the collaboration process not automatically transferred to the response fields?**
The collaboration feature allows multiple people to work together simultaneously, not just one person. Because responses from different stakeholders may vary, the data is not automatically transferred to the final response field but is displayed below it and must be manually entered by the admin.

**Why is a Human Rights related matter only shown when I evaluate a "potential" impact and not an "actual" impact?**

Because a Human Rights impact is only relevant for the calculation of Impact-Materiality in cases of potential impacts, not actual impacts, as the likelihood carries less relevance than the severity in the calculation for potential impacts if it is a human rights-related impact. See the decision tree and the calculation logic:

If it is a potential negative impact related to human rights, likelihood has less relevance. Daato uses a weighting of 2:1, thus:

Materiality = (Likelihood + Severity*2) / 2

![Image](../../99-source-freshdesk/assets/articles/103000295596/image-011.png)

### Step-by-Step: How to Create an Impact and Evaluate it's Materiality

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000315780-step-by-step-how-to-create-an-impact-and-evaluate-it-s-materiality](https://daato.freshdesk.com/en/support/solutions/articles/103000315780-step-by-step-how-to-create-an-impact-and-evaluate-it-s-materiality)

At Daato, the double materiality analysis begins with the "Long List" of all sustainability topics, sub-topics, and sub-sub-topics from the ESRS (AR 16). Before creating an impact, you first need to determine which sustainability topics are relevant to your company because you expect impacts, risks, or opportunities in those areas.


### **Step 1:******Mark the Sustainability Topic where the Impact will be Classified as Relevant****

For example, if you expect one or more impacts in the area of climate change, such as your company emitting CO2 and thereby contributing to climate change, you begin by marking the "Climate Protection" sustainability topic as relevant in Step 1 of the materiality analysis on Daato. By doing this, you ensure that you can record impacts, risks, and opportunities in this topic area in the next step.


### **Step 2:******Create and Describe the Impact****

In the second step, you can now record the relevant impact. To do this, go to Step 2 "Identifying IROs" and select one of the sustainability topics. Daato already suggests various IROs (Impacts, Risks, Opportunities) that may be relevant to you. If so, adjust them to fit your company's context, especially in terms of naming and description. If not, you can delete these IROs. Now, you can also record the impact you wanted to document in the area of climate change. Be as specific as possible in describing the impact, such as not just "CO2 emissions" but, for example, "CO2 emissions resulting from steel production at our factories." Further details can be added in the description field.


### **Step 3:******Classify and Evaluate the Impact****

After documenting the impact, move on to Step 3 of the materiality analysis: evaluating the IROs. To continue with our example, open the sustainability topic "Climate Change" again and click on "Evaluate" next to the impact "CO2 emissions resulting from steel production at our factories." This opens a form with various questions to first classify the impact correctly and then evaluate it. You'll need to specify whether the impact is positive or negative, actual or potential. Based on these choices, you'll be asked questions to assess the impact, such as about the scale, scope, irreversibility, and likelihood.

Our chosen impact, "CO2 emissions resulting from steel production at our factories," would be classified as an actual, negative impact. Additionally, we'd indicate that it applies to the entire organization, not just a subsidiary or supply chain. Next, we'd evaluate the severity of the impact, calculated as: (Scale + Scope + Irreversibility) / 3.

- The **scale** of the impact reflects the severity of the negative impact. Since CO2 emissions contribute to global warming, we'd rate the scale as high.
- The **scope** of the impact refers to its reach. As our company only operates two factories with limited production, the CO2 emissions are limited in scale, so we'd rate the scope as moderate.
- The **irreversibility** would be rated as "very hard to remedy," as although there are possibilities for reversing CO2 emissions, these solutions are still in their early stages.

  > Video: [HeyGen video player](https://app.heygen.com/embeds/e889912ea5154bf5a7b1857de8ecc7e9)
