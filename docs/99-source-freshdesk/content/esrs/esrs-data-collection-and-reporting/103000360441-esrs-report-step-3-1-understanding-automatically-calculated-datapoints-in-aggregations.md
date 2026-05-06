---
title: "ESRS report, step 3 (1): Understanding Automatically Calculated Datapoints in Aggregations"
source_url: "https://daato.freshdesk.com/en/support/solutions/articles/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations"
article_id: "103000360441"
category: "ESRS"
folder: "ESRS Data Collection & Reporting"
breadcrumbs: ["ESRS", "ESRS Data Collection & Reporting"]
modified: "Tue, 21 Apr at 10:13 AM"
fetched_at: "2026-05-05T10:42:47+02:00"
---

# ESRS report, step 3 (1): Understanding Automatically Calculated Datapoints in Aggregations

Source: [https://daato.freshdesk.com/en/support/solutions/articles/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations](https://daato.freshdesk.com/en/support/solutions/articles/103000360441-esrs-report-step-3-1-understanding-automatically-calculated-datapoints-in-aggregations)

Path: ESRS > ESRS Data Collection & Reporting

Some datapoints in the questionnaire are **automatically calculated** based on values entered in earlier datapoints. While this simplifies data entry and improves consistency, it can lead to confusion, especially when using an aggregation as data collection method, where values from multiple entities are combined.

This article explains how these calculations work and offers best practices to ensure smooth collaboration and accurate data outcomes.

**General behavior:**
Some datapoints are automatically calculated using values entered in previous datapoints. When a user clicks into one of these fields, a notification appears informing them that the value is automatically calculated.
At this point, the user can choose to deactivate the automatic calculation and enter a manual value instead. This action is **irreversible -**once deactivated, the system will no longer calculate the value, and only manual input will be possible.

In aggregation scenarios, the system **automatically adds** the values entered by the participating entities. These totals are then used for further automatic calculations (e.g. percentages, ratios). The **admin or module manager** can see both the individual inputs from each entity and the automatically calculated total. This setup helps provide transparency but can become confusing if users edit calculated values manually or in the wrong order.

How Aggregation Works:

- The system **automatically sums or combines** values from multiple participating entities.
- These totals are then used to calculate additional metrics (e.g., **ratios, percentages, averages**).
- Admins and module managers can view:- Each entity's **individual entries**
  - The **system-calculated total** across entities

**Aggregation of averages and weighted values:**
For certain datapoints - especially averages such as those used in **Gender Pay Gap** calculations - the system applies **weighted aggregation instead of simple averaging**. This means that entity-level values are not treated equally, but are combined based on their relative size (e.g. number of employees), ensuring that larger entities have a proportionate impact on the final result.

To enable this calculation, the required underlying data (such as employee headcount, including relevant breakdowns like gender) must be available and aggregated across the participating entities. The system uses these underlying values as weights to calculate a methodologically correct group-level result.

If this underlying data is missing, incomplete, or not part of the aggregation setup, the system cannot perform the weighted calculation. In such cases, the datapoint will not be calculated automatically and must be entered manually at group level to ensure accuracy.

**Best Practice Steps for users participating in an aggregation:**

1. **Follow the order of datapoints**
   Enter data in the sequence in which DPs are presented. This ensures that when a user reaches a datapoint with an automatic calculation, the necessary input values are already in place, allowing the system to calculate the value automatically. The user then only needs to review it.
2. **Avoid editing automatically calculated DPs**
   To avoid the irreversible cancellation of an automatic calculation, these DPs should be left as auto-calculated wherever possible.

Click "Cancel"

![Image](../../../assets/articles/103000360441/image-001.png)

Fill out Datapoints in order

![Image](../../../assets/articles/103000360441/image-002.png)

![Image](../../../assets/articles/103000360441/image-003.png)

The automatic calculation will fill the value automatically

![Image](../../../assets/articles/103000360441/image-004.png)


#### **For Users Overseeing an Aggregation (e.g. Admins, Module Managers)**

1. **Wait for All Entities to Enter Data**- Ensure that each participating entity has completed inputs for all datapoints that feed into auto-calculated fields.
2. **(Optional) Mark Dependent Datapoints as “Complete”**- This can help freeze values and prevent accidental changes after calculations are performed.
3. **Check for Auto-Calculated Totals**- Once all inputs are in, the system will automatically calculate the totals **unless a field has been manually overridden**.

Review the answers

![Image](../../../assets/articles/103000360441/image-005.png)

Values are automatically added

![Image](../../../assets/articles/103000360441/image-006.png)

![Image](../../../assets/articles/103000360441/image-007.png)
