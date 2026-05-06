---
title: "Financial Data"
module: "EU Taxonomy"
flow: "Setup"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/adding-financial-data-for-eu-taxonomy/103000312646-adding-financial-data.md"
---

# Financial Data

## Purpose

Financial Data captures turnover, CapEx, and OpEx information for selected EU Taxonomy activities so the product can calculate eligibility and alignment KPIs and generate the Taxonomy table.

## User Roles And Permissions

- Entity managers and module managers can enter financial information in contexts they manage.
- Approvers can review financial information as part of entity or report approval.
- Module managers can use Accounting standards where settings permissions are available.

## Entry Points

- Open **EU Taxonomy** from **Modules**.
- Open the relevant report/entity from **Reports**.
- Select **Financial Information** from the EU Taxonomy step navigation.
- Select the relevant activity and choose the available financial information mode.

## Main User Flow

1. Select taxonomy activities in Eligibility.
2. Complete or progress the related assessment steps.
3. Open **Financial Information**.
4. Select the activity that needs financial data.
5. Enter financial values or detailed booking-level information, depending on the selected mode.
6. Save the information and complete the step when all required values are present.
7. Use Analytics & Reporting to review the calculated KPIs.

## System Behavior

- Financial information is collected per report/entity/activity.
- The product supports total-value entry and more detailed booking-level entry.
- Accounting standards can support classification when booking-level data is used.
- The financial information step feeds dashboards and report export.

## Data Model

- Financial information stores values for CAPEX, OPEX, and Turnover.
- Booking-level records can store project/activity classification and financial amounts.
- Report-level settings store financial information mode and accounting standard usage.

## States And Statuses

- The financial information step starts as not started or in progress.
- It becomes complete when required financial information has been provided.
- Entity submission remains blocked until financial information and the other required steps are complete.

## Validation And Error Handling

- Required financial values must be present before completing the step.
- Values must be provided in the expected numeric format.
- Booking-level classification depends on the configured accounting standards and selected activity context.

## Imports, Exports, And Integrations

- Accounting standards integrate with booking classification.
- Financial values feed analytics, dashboard calculations, and the exported Taxonomy table.

## Notifications

- Financial data entry itself does not send notifications.
- Requests sent from related datapoints or review actions can create notifications.

## Edge Cases

- Parent-company-only reports use the same financial information concept without selecting reporting entities.
- Entity-based reports store financial information per selected entity.
- Incorrect or missing activity classification can lead to incomplete analytics and export output.

## Source Evidence

- [Adding financial data](../../99-source-freshdesk/content/eu-taxonomy/adding-financial-data-for-eu-taxonomy/103000312646-adding-financial-data.md)

## Code Exploration Checklist

- Financial information route and step behavior reviewed.
- Simple and detailed financial data concepts documented.
- Dashboard/export dependencies documented.

## Imported Freshdesk Content

### Adding financial data

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312646-adding-financial-data](https://daato.freshdesk.com/en/support/solutions/articles/103000312646-adding-financial-data)

Adding financial data is necessary for Daato to calculate your specific taxonomy eligibility and compliance. You can then choose whether to use the simple or the more advanced method. The difference: with the simple method, you only provide total sums, while with the advanced method, you include every single booking.

![Image](../../99-source-freshdesk/assets/articles/103000312646/image-001.png)

Here’s how it works in detail:

1. In both processes, you specify the total revenue, CAPEX, and OPEX of your company.

   To calculate how much of your revenue, CAPEX, and OPEX is taxonomy-eligible and compliant, we need the total values. You can simply enter these into the corresponding fields.
2. You assign your revenue, CAPEX, and OPEX to your activities (and possibly sub-activities).

   You now need to assign partial revenues, CAPEX, and OPEX to your activities and sub-activities. This is the only way Daato can calculate the percentage of taxonomy eligibility and compliance. There are two ways to do this in the system:

    1. Simple: You enter the overall numbers per activity, i.e., the revenue, CAPEX, and OPEX per activity or sub-activity.


      ![Image](../../99-source-freshdesk/assets/articles/103000312646/image-002.png)
   2. Advanced: You upload all financial accounting entries from the revenue, CAPEX, and OPEX categories and then assign them to the respective activities or sub-activities. This allows you to document the entries directly in the tool, which can be useful for auditors. To simplify this process, you can also upload an accounting standard. There is a dedicated menu for this in the module. There, you can assign specific accounts to the revenue, CAPEX, or OPEX criteria, ensuring that the entries are assigned to the correct categories when uploaded into Daato.


      ![Image](../../99-source-freshdesk/assets/articles/103000312646/image-003.png)
3. Daato calculates taxonomy eligibility and compliance.

   Once you have added the financial data for your entire company, as well as the activities and sub-activities, Daato automatically calculates your taxonomy eligibility and compliance in the background.

   > Video: [HeyGen video player](https://app.heygen.com/embeds/8bab18fb38954c57ab980973e57e61b1)
