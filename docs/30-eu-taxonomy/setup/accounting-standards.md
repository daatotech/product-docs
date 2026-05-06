---
title: "Accounting Standards"
module: "EU Taxonomy"
flow: "Setup"
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/accounting-standards/103000306882-accounting-standards.md"
---

# Accounting Standards

## Purpose

Accounting standards let EU Taxonomy users define classification rules that support booking-level financial data classification for Taxonomy reporting.

## User Roles And Permissions

- Users need EU Taxonomy module access to see the EU Taxonomy left navigation.
- Access to **Accounting standards** is controlled by EU Taxonomy settings/account-standard permissions.
- Module managers and admins can use this area when their permissions include the required settings access.

## Entry Points

- Open **Modules** and select **EU Taxonomy**.
- In the EU Taxonomy left navigation, click **Accounting standards**.

## Main User Flow

1. Open **Accounting standards** from the EU Taxonomy left navigation.
2. Create or review the accounting standard used for booking-level classification.
3. Define or maintain classification rules that map booking data to taxonomy-relevant activities or categories.
4. Use the standard when entering or uploading detailed financial information.

## System Behavior

- Accounting standards are module settings, separate from report creation and entity data collection.
- Standards support the financial information workflow, especially when using detailed booking data.
- The page is protected by EU Taxonomy settings permissions.

## Data Model

- Accounting standard records are stored separately from individual reports.
- Financial information can reference accounting standard settings when booking-level classification is used.

## States And Statuses

- Standards can exist independently of a report.
- A report can use financial information settings that determine whether and how accounting standards are applied.

## Validation And Error Handling

- Users without the required EU Taxonomy settings permission cannot access the page.
- Incomplete accounting standard setup can reduce the usefulness of detailed booking-level classification.

## Imports, Exports, And Integrations

- Accounting standards integrate with financial data and booking classification.
- They support downstream analytics and export by improving data categorization.

## Notifications

- Accounting standard changes do not trigger data collection or request notifications by themselves.

## Edge Cases

- Accounting standards are reached from the EU Taxonomy module navigation, not from global User management or Reporting structure.
- Entity assignments do not affect whether the Accounting standards page exists; permissions control access.

## Source Evidence

- [Accounting standards](../../99-source-freshdesk/content/eu-taxonomy/accounting-standards/103000306882-accounting-standards.md)

## Code Exploration Checklist

- Accounting standards entry point validated in EU Taxonomy left navigation.
- Settings permission gate reviewed in route configuration.
- Relationship to financial information documented.

## Imported Freshdesk Content

### Accounting standards

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000306882-accounting-standards](https://daato.freshdesk.com/en/support/solutions/articles/103000306882-accounting-standards)

To speed up the process of uploading thousands or more booking data entries, and especially their classification, you can use our feature for creating accounting standards. To do this, click on the "Accounting Standards" menu button in the navigation bar on the left side.

![Image](../../99-source-freshdesk/assets/articles/103000306882/image-001.png)

You now have two options to add an accounting standard — with or without Daato's support/onboarding.

**Creating an Accounting Standard with Onboarding**

Daato has developed a simplified onboarding flow to make adding accounting standards as easy as possible. The first step is to provide a descriptive name (e.g., HGB) and the year.

![Image](../../99-source-freshdesk/assets/articles/103000306882/image-002.png)

In the second step, you can add various accounts to a table and sort them into revenue, CAPEX, and OPEX categories. This allows for direct classification into these categories when uploading your financial data. You can also download this table as a template, fill it out in Excel, and upload it again.

![Image](../../99-source-freshdesk/assets/articles/103000306882/image-003.png)

Once all the information is uploaded, you will see a result like the following. When uploading financial data, you will benefit from this by being able to classify the data according to accounts.

![Image](../../99-source-freshdesk/assets/articles/103000306882/image-004.png)
