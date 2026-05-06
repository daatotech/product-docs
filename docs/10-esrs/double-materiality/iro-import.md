---
title: "IRO Import"
module: "ESRS"
flow: "Double Materiality"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/dma-double-materiality/103000316663-upload-iros-into-the-dm-process.md"
---

# IRO Import

## Purpose

It explains the import path for IRO data.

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

- [Upload IROs into the DM process](../../99-source-freshdesk/content/esrs/dma-double-materiality/103000316663-upload-iros-into-the-dm-process.md)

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

### Upload IROs into the DM process

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000316663-upload-iros-into-the-dm-process](https://daato.freshdesk.com/en/support/solutions/articles/103000316663-upload-iros-into-the-dm-process)

**How to Upload IROs**

If you have already conducted a materiality assessment and simply want to**import the IROs** into Daato, or if you have IROs from an industry initiative that you wish to assess for your company using Daato, you can easily import them.

At the same time, you can also use **our IRO suggestions** tailored for specific sectors, which we have created based on research and available sustainability reports -> more below.

> Video: [HeyGen video player](https://app.heygen.com/embeds/f988f362c26e45c595007948c8ee0f30)

**Here’s how it works:**

In Step 2 of the materiality assessment, “Identify IROs,” scroll to the bottom of the page and click on “Import.”

![Image](../../99-source-freshdesk/assets/articles/103000316663/image-001.png)

A window will open, allowing you to download a template, which you can then fill with your IROs and re-upload.

**Here are some tips to ensure a smooth IRO import:**

- **Check the language version**: Download the template in the same language you intend to upload it. The template language is determined by the tool's language setting at the time of download.
- **Maintain the template structure**: Use the predefined columns in the template. Modifying or adding columns may cause upload errors.
- **Keep dropdown values unchanged**: Use only the predefined selection options. Changing capitalisation, adding symbols, or entering custom values can cause errors.
- **Fill in required fields**: The columns "Name," "Description," and "Sustainability matter" are mandatory.
- **Optional information**: The "Source" column can be filled in optionally.
- **Additional details for IRO descriptions**: The "Timeframe" column, as well as the "Actual or Potential" and "Negative or Positive" columns for impacts, are generally required. Alternatively, these details can be added directly in Daato in Step 2 .
- **Manual assessment**: The "Manual assessment" column allows you to enter a result directly without going through the Daato's evaluation logic. In this case, the standard assessment criteria (Scale, Scope, Likelihood, Irreversibility) do not need to be filled in. If you want to use these criteria and apply the calculation logic, leave the "Manual assessment" column blank and complete the evaluation in Step 3.

**Use Our IRO Suggestions**

At Daato, we offer sector-specific IROs, which can be downloaded as an Excel file here and uploaded directly into the tool. These IROs are based on extensive research, professional literature, and, for example, sustainability reports from companies within these sectors. Our focus is on the 40 sectors specified by EFRAG.

**Each Excel file includes:**

- **Relevant IROs for Your Sector:** A curated list of IROs that are most likely material for companies in your sector. This saves you time by narrowing down the selection of key IROs relevant to your business activities.
- **Detailed Explanations:** Each IRO is accompanied by explanations of why it may be relevant to your sector. This helps you understand the significance of each IRO and how it relates to your operations, stakeholder expectations, and regulatory requirements.

****How to Use the IROs:****

- **Download Files:** Download the Excel file that corresponds to your sector from Daato’s resource library. ATTENTION! - If you download multiple IRO files, please merge them into one file first and delete duplicates - or delete them in the tool after uploading. IROs are sometimes relevant for multiple sectors and therefore appear in multiple files in a similar or identical form.
- **Review and Customize:**Go through the list of IROs and explanations and identify those that are most relevant to your specific activities. You can add or remove items according to your unique context.
- **Integrate into Daato’s DM Assessment:** Use the curated list as the foundation for your materiality assessment, incorporating stakeholder feedback to align with your strategic objectives. Use the provided explanations to deepen your understanding of each IRO and to communicate their importance both internally and externally.


```
The IRO suggestion files follow the ESRS Delegated Act 2023 structure and are not aligned with the Simplified ESRS Draft.
```

****Sectors****

- Agriculture & Farming ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000318990-agriculture-and-farming.md))
- Forestry ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000318998-forestry.md))
- Construction & Engineering ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000318999-construction-and-engineering.md))
- Energy Production & Utilities ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319000-energy-production-utilities.md))
- Water & Waste Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319001-water-waste-services.md))
- Casinos & Gaming ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319002-casinos-gaming.md))
- Leisure Facilities ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319003-leisure-facilities.md))
- Capital Markets ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319004-capital-markets.md))
- Banking ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319005-banking.md))
- Insurance ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319006-insurance.md))
- Health Care ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319007-health-care.md))
- Food & Beverage Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319008-food-beverage-services.md))
- Hotels & Lodging ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319009-hotels-lodging.md))
- Aerospace & Defense ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319010-aerospace-defence.md))
- Automobiles & Other Transport Vehicles ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319011-automobiles-other-transport-vehicles.md))
- Biotechnology & Pharmaceuticals ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319012-biotechnology-pharmaceuticals.md))
- Building Products & Furnishings ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319013-building-products-furnishings.md))
- Chemicals & Biofuels ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319014-chemicals-biofuels.md))
- Construction Materials ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319015-construction-materials.md))
- Electronics ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319016-electronics.md))
- Food & Beverages ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319017-food-beverages.md))
- Machinery & Equipment ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319018-machinery-equipment.md))
- Medical Equipment & Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319019-medical-equipment-services.md))
- Metal Processing ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319020-metal-processing.md))
- Oil & Gas - Midstream & Downstream ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319021-oil-gas-midstream-downstream.md))
- Pulp, Paper & Wood Products ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319022-pulp-paper-wood-products.md))
- Textiles, Apparel, Footwear & Accessories ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319023-textiles-apparels-footwear-accessories.md))
- Tobacco ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319024-tobacco.md))
- Toys, Sporting Goods & Musical Instruments ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319025-toys-sporting-goods-musical-instruments.md))
- Coal Operations ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319026-coal-operations.md))
- Mining ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319027-mining.md))
- Oil & Gas - Upstream & Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319028-oil-gas-upstream-services.md))
- Real Estate & Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319029-real-estate-services.md))
- Advertising & Marketing ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319030-advertising-marketing.md))
- Education ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319031-education.md))
- Professional & Commercial Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319032-professional-commercial-services.md))
- Media & Communication ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319033-media-communication.md))
- Software & IT Services ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319034-software-it-services.md))
- Transportation ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319035-transportation.md))
- Wholesale & Retail Trade ([Download](../../99-source-freshdesk/content/esrs/dma-double-materiality-iro-suggestions/103000319036-wholesale-retail-trade.md))
