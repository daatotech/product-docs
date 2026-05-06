---
title: "ESRS KPI Dashboard"
module: "ESRS"
flow: "Analytics"
status: code-validated-not-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/esrs/analysis-and-dashboard/103000309518-how-to-analyse-your-sustainability-performance-along-key-esrs-kpis.md"
---

# ESRS KPI Dashboard

## Purpose

The ESRS KPI Dashboard summarizes selected quantitative ESRS indicators and target-related analytics. It is intended for performance analysis after relevant datapoints or target data exist.

## User Roles And Permissions

Users need ESRS analytics access. ESRS module managers have analytics access and target-management permissions. Entity-level visibility depends on reporting-structure permissions and available data.

## Entry Points

Open **Modules** > **ESRS** > **Analytics** or use the ESRS side navigation item **Analytics**.

## Main User Flow

1. Open **Analytics**.
2. Select the relevant ESRS report or available data scope.
3. Review KPI groups such as environmental, social, governance, and target-related views where data exists.
4. Use target actions where the user has target-management permission.

## System Behavior

The frontend builds KPI sections from ESRS analytics data and hides or filters aggregations that are not defined for the selected ESRS version. The backend contains ESRS aggregation handlers for energy, emissions, water, waste, diversity, training, safety, and related KPI groups.

## Data Model

Analytics uses report datapoints, aggregation results, ESRS target reports, and group-level target records.

## States And Statuses

Analytics depends on available report data. Empty or incomplete datapoints produce empty or partial charts rather than a separate reporting workflow state.

## Validation And Error Handling

If an aggregation is not supported by the current ESRS version, it can be hidden from the dashboard. Missing datapoint values limit chart output.

## Imports, Exports, And Integrations

Analytics reads ESRS reporting and target data. It does not replace report exports.

## Notifications

Analytics does not send requests by itself.

## Edge Cases

Do not treat Analytics as the place where users answer ESRS datapoints. Data entry happens in **Reporting** or related request workflows.

## Source Evidence

- [How to analyse your sustainability performance along key ESRS KPIs](../../99-source-freshdesk/content/esrs/analysis-and-dashboard/103000309518-how-to-analyse-your-sustainability-performance-along-key-esrs-kpis.md)

Validation evidence: Code-validated against the current core repository on 2026-05-06. No full live UI pass was completed for this specific page.

## Code Exploration Checklist

- Frontend and API implementation references checked on 2026-05-06.
- Relevant permission gates, creation forms, step labels, report state, and import/export surfaces reviewed where applicable.
- Implementation references for future debugging:
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Analytics/EsrsAnalytics.tsx`
- `apps/api/src/app/esrs/esrs-analytics`
- `libs/model/src/esrs/esrs-analytics.ts`

## Imported Freshdesk Content

### How to analyse your sustainability performance along key ESRS KPIs

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000309518-how-to-analyse-your-sustainability-performance-along-key-esrs-kpis](https://daato.freshdesk.com/en/support/solutions/articles/103000309518-how-to-analyse-your-sustainability-performance-along-key-esrs-kpis)

To get an overview of your performance across the most relevant ESRS KPIs, you can use the dashboard under the "Analyses" menu item.

In the "Overview" section, KPIs from various ESRS standards are displayed, and in the more specific menu items (e.g., Climate Change, etc.), you will find more detailed KPIs.

![Image](../../99-source-freshdesk/assets/articles/103000309518/image-001.png)

Within the various KPIs, you can also dive deeper into the numbers by changing the grouping and clicking on the different units, for example. By clicking on the symbol with the three dots, the graph can also be downloaded.

![Image](../../99-source-freshdesk/assets/articles/103000309518/image-002.png)
