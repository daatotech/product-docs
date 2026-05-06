---
title: "Stakeholder Surveys"
module: "ESRS"
flow: "Double Materiality"
status: code-and-live-partially-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment.md"
---

# Stakeholder Surveys

## Purpose

It explains stakeholder survey entry points and current request behavior.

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

- [How to involve stakeholders in the Double Materiality Assessment](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment.md)

Validation evidence: Partially live-validated on 2026-05-06 in `https://hop-ass.daato.io`: the related screen, modal, or navigation was checked, but the full downstream user flow was not completed end to end because it requires additional assigned users, source reports, or data volume.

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

### How to involve stakeholders in the Double Materiality Assessment

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment](https://daato.freshdesk.com/en/support/solutions/articles/103000311089-how-to-involve-stakeholders-in-the-double-materiality-assessment)

With Daato, you can involve stakeholders in several steps of the double materiality analysis. In this article, you will learn how it works.

If you first want to know which stakeholders you should involve and how to set them up in Daato, you can find that information **[here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment.md)** and **[here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269070-add-and-manage-stakeholders.md)**.

**Step 1: Conducting the definition of relevant sustainability topics with stakeholders**

> Video: [HeyGen video player](https://app.heygen.com/embeds/e64ab8d23df64ca497e3dd120b835dde)

You can involve all stakeholders that you have previously set up in Daato in defining relevant sustainability topics and ask them to assess the importance of each topic, ranging from "very low" to "very high." Stakeholders also have the opportunity to suggest additional company-specific topics.

You can create the survey using the following button:

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-001.png)

Now, you can create the survey in three steps:

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-002.png)

After providing some information, in the second step, you can select which stakeholders will be included in the survey:

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-003.png)

After selecting the stakeholders, you can set a deadline for responses and draft a message to both internal and external stakeholders:

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-004.png)

Your stakeholder will then receive an email and be invited to Daato. By clicking on the link in the email, the stakeholder will be directed to the survey, where they will see the assigned ESG categories and sustainability topics (see screenshot below):

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-005.png)

Please note that each invited stakeholder will only see the sustainability topics assigned to them when you initially set up the stakeholder.

Based on the survey results, you can then see how relevant your stakeholders consider the sustainability topics and whether they suggest any company-specific topics. Based on this, you can decide, using the toggle switch, whether to classify the topics as relevant or not and whether to include the company-specific topics (under the "Proposed Sustainability Topics" tab).

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-006.png)

**Step 2: Identifying IROs**

> Video: [HeyGen video player](https://app.heygen.com/embeds/3932d63e0ef24d5fbb215bca10b06d5c)

You can also involve stakeholders in the identification of IROs. This works similarly via the survey button in step 2.

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-007.png)

The steps for sending the survey are the same as described in step 1 above — you select the stakeholders, set a deadline, and compose a message.

Your stakeholder will then receive an email and be invited to Daato. By clicking on the link in the email, the stakeholder will be directed to the survey, where they will see the assigned ESG categories and sustainability topics (see screenshot below). The stakeholder can now assess the relevance of the IROs and suggest new IROs.

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-008.png)

Based on the survey results, you can then see how relevant your stakeholders consider the IROs and whether they suggest company-specific IROs. Based on this, you can decide, using the toggle switch, whether to classify the IROs as relevant or not and whether to include the newly proposed IROs (under the "Proposed IROs" tab).

**Step 3: IRO assessment**

> Video: [HeyGen video player](https://app.heygen.com/embeds/49ce4a2e593d463a8ec35c1c1dab5476)

You can also seek support and involve your stakeholders when evaluating the IROs. Unlike the previous steps, this is not done through a survey, but rather via the "Collaboration" feature in Daato. To do this, click on "Evaluate" next to one of the IROs and then on "Start Collaboration."

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-009.jpeg)

You can now involve relevant stakeholders to assist you in this evaluation, leave a message, give the query a title, and set a deadline.

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-010.jpeg)

The recipients can then add their responses to all evaluation criteria, which you will see under each respective entry.

![Image](../../99-source-freshdesk/assets/articles/103000311089/image-011.jpeg)

Afterward, you can decide which stakeholder inputs you want to include in your final evaluation.

> Video: [HeyGen video player](https://app.heygen.com/embeds/9cb458c1317b41c7b3b9614054aa3190)

**![Image](../../99-source-freshdesk/assets/articles/103000311089/image-012.png)Do stakeholders need to log in to the system to answer surveys?**
Yes.

**Can and should I assign individual stakeholders to multiple groups?**
No, this is not possible. When creating groups, you should therefore focus on the topics the respective stakeholder or stakeholders in the group should assess, rather than which group within your organization they belong to.

**Can I assign topics only to groups, or also to individual stakeholders?**
Topics can only be assigned to groups. If you want to assign specific topics to just one stakeholder, you will need to create a group for them.

**Can I conduct multiple surveys simultaneously?**
No, only one survey can be conducted at a time. Therefore, it is especially important that you take the time to add and involve all relevant stakeholders before starting the survey. The different stakeholders will not be aware of who else is participating or being surveyed, so surveys with internal and external stakeholders should be conducted at the same time.

**Can I modify surveys after they have been sent?**
No. Only the due date can be changed. If you make that change, stakeholders don't receive any new information, the due date is just changed for the requests.

**Are the results of past surveys saved when I create a new one?**
No. If you do need results from a past survey, please contact us.

**Why are stakeholder responses in Step 3 of the collaboration process not automatically transferred to the response fields?**
The collaboration feature allows multiple people to work together simultaneously, not just one person. Because responses from different stakeholders may vary, the data is not automatically transferred to the final response field but is displayed below it and must be manually entered by the admin.

**In which language do stakeholders see the queries?**

Stakeholders can set the language themselves in the software by clicking on their user profile and changing the language there.

**When are stakeholder changes in DMA surveys reflected?**
In surveys in Step 1 and Step 2 the changes made within the requests from the stakeholders are visible live for the admin/module manager in the section "partial results" even before the request was submitted. If a stakeholder submits the request, this closes the requests and the stakeholder can’t edit anymore.

In a collaboration in Step 3 changes that stakeholder make in their requests are not instantly reflected for the admin/module manager. Only when the stakeholder submits the assessment the answers will be displayed below the requested datapoint. Even though the assessment is closed for the stakeholder, the request can be re-send/re-opened by the admin/module manager.

**When are stakeholder requests completed in the DMA?**

When an Admin / Module Manager sends a request to a stakeholder and the stakeholder submits their request, then the request is automatically “completed”.

When the stakeholder that received the request forwards the request to a another stakeholder, this stakeholder submits their request, then their request is “in review” and needs to be accepted by the first stakeholder first, before it is “completed”.
