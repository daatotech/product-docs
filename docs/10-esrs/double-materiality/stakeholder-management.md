---
title: "Stakeholder Management"
module: "ESRS"
flow: "Double Materiality"
status: code-and-live-partially-validated
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000269070-add-and-manage-stakeholders.md"
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment.md"
---

# Stakeholder Management

## Purpose

It explains the stakeholder list used before or during DMA surveys.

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

- [Add and manage stakeholders](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269070-add-and-manage-stakeholders.md)
- [Which stakeholders to involve in your double materiality assessment?](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment.md)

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

### Add and manage stakeholders

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000269070-add-and-manage-stakeholders](https://daato.freshdesk.com/en/support/solutions/articles/103000269070-add-and-manage-stakeholders)

According to the ESRS, stakeholder consultation is essential in order to gain a comprehensive understanding of a company's actual and potential impact on people and the environment. It enables the relevance and urgency of sustainability issues to be recognised and highlighted from the perspective of those affected. This process promotes transparency and helps to continuously improve the company's sustainability strategies and goals by ensuring that the voices of stakeholders are heard and taken into account. Stakeholder engagement is not only central to identifying and assessing impacts, but also supports the credibility and acceptance of sustainability reporting.

Daato offers the option of storing internal and external stakeholder groups as well as individual stakeholders in the tool and assigning them specific sustainability concerns and a corresponding weighting. It is also possible to document which organisation the stakeholders belong to and what relationship they have with the company. All stakeholders and groups entered can then be included in surveys and used to assess sustainability issues and impacts, risks and opportunities.

You can find out more about why stakeholders should be consulted and which stakeholders should be involved [here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment.md).

> Video: [HeyGen video player](https://app.heygen.com/embeds/212b6301aacd4e37b46648a085b4693d)


> Video: [Video Player](https://videos.sproutvideo.com/embed/4d90dbbb1b13eac1c4/6402cb4f4908474e)

**How it works:**

You can access the ‘Stakeholder Management’ tab in the ‘Double Materiality Materiality Analysis’ section of the ESRS reporting module.

![Image](../../99-source-freshdesk/assets/articles/103000269070/image-001.png)

At Daato, stakeholders can be divided into two categories: internal (internal colleagues) and external (external stakeholders such as NGOs, investors, etc.).

![Image](../../99-source-freshdesk/assets/articles/103000269070/image-002.png)

Within each category, whether internal or external, the stakeholders are categorised into groups. By clicking on ‘Add’, you can first create a new group (e.g. Climate NGOs) and then create individual stakeholders and assign them to their respective group.

![Image](../../99-source-freshdesk/assets/articles/103000269070/image-003.png)

At group level, you can define **which sustainability topics are relevant for the stakeholders in the group and should be assessed by them**. For example, assign only the areas of environment and governance to the group, or in the area of environment even only the topic of climate change. The stakeholder is then only given the opportunity to add / evaluate these topics or IROs in these areas as part of the surveys.

You can also set the **weighting**of the stakeholder group's evaluation for your evaluation. This serves to weigh up the opinion of each group. You can therefore assign one group a higher relevance for a certain topic if, for example, their opinion is more relevant because this group has a higher level of expertise and another group a lower one. This is taken into account when we aggregate the individual stakeholder scores into a final score using weighted averages. Please note that you MUST define the relevance of the group for each selected sustainability topic in order to proceed.

![Image](../../99-source-freshdesk/assets/articles/103000269070/image-004.png)

To find out more about our valuation model as part of the double materiality analysis, click [here](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000280751-the-double-materiality-process-on-daato.md).

**Frequently Asked Questions:Can I upload stakeholders?**
Yes.

**Do stakeholders need to log in to the system to answer surveys?**
Yes.

**Can and should I assign individual stakeholders to multiple groups?**
No, this is not possible. When creating groups, you should therefore focus on the topics the respective stakeholder or stakeholders in the group should assess, rather than which group within your organization they belong to.

**Can I assign topics only to groups, or also to individual stakeholders?**
Topics can only be assigned to groups. If you want to assign specific topics to just one stakeholder, you will need to create a group for them.

### Which stakeholders to involve in your double materiality assessment?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment-](https://daato.freshdesk.com/en/support/solutions/articles/103000296692-which-stakeholders-to-involve-in-your-double-materiality-assessment-)

If you are dealing with the materiality analysis as part of the ESRS for the first time, you may be asking yourself which stakeholders should be involved. We will try to explain this pragmatically in this article.

If you already know which stakeholders you want to involve, you can find out how this works here: [Link](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000269070-add-and-manage-stakeholders.md).

The ESRS identify two groups of stakeholders in relation to sustainability reports: (1) affected stakeholders and (2) users of sustainability reports.

- Affected stakeholders are stakeholders who are affected by the actions of your company and its potential impacts.
- Users of sustainability reports, on the other hand, are, for example, investors, NGOs or other independent parties.

While it can make sense to include representatives of both groups in the materiality analysis, you should first ask yourself who can best help you assess the ESRS sustainability topics and IROs.

In most cases, these are primarily **colleagues from your own company**. They deal with the impacts, risks and opportunities (IROs) of your company on a daily basis - naturally in different functions and with a focus on different topics - and are the best-informed stakeholders for you to get support in the assessment steps of the double materiality analysis.


| **Stakeholder Group** | **Potentially Related Topics** |
| --- | --- |
| Top Management | All, but depending on the area of responsibility |
| HR / Personnel | Social topics |
| Sustainability / Environmental Management / EHS | Environmental topics |
| Compliance | Governance topics |
| Finance / Risk Management | Financial risks and opportunities |

Secondly, you should consider involving **a****ffected stakeholder**s. This is particularly important when assessing impacts. Relevant stakeholders can include suppliers or even employees in the value chain, as well as employee representatives and even NGOs as indirect representatives, for example, of nature. They may have a different perspective on your company and provide valuable input.

Thirdly, there is the option to involve **users of sustainability reports**, such as investors. They can especially help in assessing financial risks and opportunities.


| **Stakeholder Group** | **Potentially Related Topics** |
| --- | --- |
| Environmental NGOs | Environmental impacts |
| Investors | Financial opportunities and risks |
| Labor Unions | Social issues |
| Auditors / Law Firms | Governance topics |

In general, it is important to apply the **principle of appropriateness**. Depending on the size of the company, it may make sense to involve either more or fewer stakeholders to capture and assess all the different potential impacts, risks, and opportunities. Be sure to include the necessary stakeholders without overcomplicating things. Some companies, for example, conduct surveys with thousands of customers or suppliers – the relevance of these surveys is often very low and is therefore heavily criticized within the expert community.
