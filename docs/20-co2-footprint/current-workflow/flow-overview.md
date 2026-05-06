---
title: "CO2 Current Workflow Overview"
module: "CO2 Footprint"
flow: "Current Workflow"
status: scaffolded-for-codebase-enrichment
source_count: 3
source_articles:
  - "docs/99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000304369-how-to-get-started-with-co2-footprinting.md"
  - "docs/99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000362076-how-to-get-started-with-the-new-co2-footprinting-workflow.md"
  - "docs/99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000356756-welcome-to-the-new-co2-workflow.md"
---

# CO2 Current Workflow Overview

## Purpose

Canonical product-behavior page for CO2 Current Workflow Overview. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

## User Roles And Permissions

To be enriched from the codebase.

## Entry Points

To be enriched from the codebase.

## Main User Flow

To be enriched from the codebase.

## System Behavior

To be enriched from the codebase.

## Data Model

To be enriched from the codebase.

## States And Statuses

To be enriched from the codebase.

## Validation And Error Handling

To be enriched from the codebase.

## Imports, Exports, And Integrations

To be enriched from the codebase.

## Notifications

To be enriched from the codebase.

## Edge Cases

To be enriched from the codebase.

## Source Evidence

- [How to get started with CO2-Footprinting](../../99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000304369-how-to-get-started-with-co2-footprinting.md)
- [How to get started with the new CO2-footprinting workflow](../../99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000362076-how-to-get-started-with-the-new-co2-footprinting-workflow.md)
- [Welcome to the new CO2 workflow](../../99-source-freshdesk/content/how-to-get-started/co2-footprinting/103000356756-welcome-to-the-new-co2-workflow.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### How to get started with CO2-Footprinting

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000304369-how-to-get-started-with-co2-footprinting](https://daato.freshdesk.com/en/support/solutions/articles/103000304369-how-to-get-started-with-co2-footprinting)

The CO2 module helps you calculate your carbon footprint based on the GHG protocol. In this article, we'll show you how to get started.

> Video: [HeyGen video player](https://app.heygen.com/embeds/3b1fe24f414e4f2c9caf5422dd31cae0)


### **Defining Reporting Boundaries**

To begin, you should determine which parts of your company should be included in the CO2 footprint calculation. We recommend using a control approach (based on financial or operational control). On Daato, this works by assigning the relevant entities within your organizational structure to be included in the data collection for the CO2 module. If this has already been done, you should assign the relevant managers and approvers for the CO2 module.


### **Create Your First CO2 Report**

To create your first CO2 report, click on "Data Collection" in the menu bar, then "New Report." You can then choose the year for which you want to create the climate report, select the emission factors you want to use, and set a deadline for your entities to submit their data. In the next step, you’ll choose which units and sub-units should be included in this CO2 report and should submit data accordingly. Here's how it works:


> Video: [HeyGen video player](https://app.heygen.com/embeds/d798e1390f1a43c8babe13c5ad9a1477)

**You click on "New Report."![Image](../../99-source-freshdesk/assets/articles/103000304369/image-001.png)**

You select the year for the report, the version of the emission factors (more on this below or here), and the deadline.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-002.png)

You select the units from your organizational structure from which you want to collect data.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-003.png)

**Hooray! Your first CO2 report is now created.**

Here we provide some background information on the individual steps:


### Selecting Emission Factors

Part of creating a new CO2 report is selecting the emission factor database. The emission factor databases you have set up in the "Emission Factors" menu will be displayed here. By default, Daato provides all customers with the emissions database from Climatiq, a provider that brings together the most widely recognized emissions factor databases on one platform. You now need to select the appropriate emission factor database version that will be used to calculate the CO2 report.

> Video: [HeyGen video player](https://app.heygen.com/embeds/b1788e4442f648e09ab4e2c72392a577)


### Selecting Entities

Selecting the entities stored in your organizational structure allows you to determine from which entities data will be automatically collected and aggregated.

Once you have set up your first carbon footprint report by creating a report, click on "Open" to access the carbon footprint module.

There, you will find two steps:

**Define Default Activities (OPTIONAL)**

Many customers find it useful to predefine emission-relevant activities at the highest possible organizational level so that individual entities only need to enter their consumption data, rather than searching for all activities themselves. This can be done in this step.

**Important:** This step is optional. If you do not wish to add default activities, you can simply complete and skip this step, proceeding directly to Step 2 (Data Collection), where your entities can enter their own activities.

For example, you can click the blue "Add Activity" button to define default activities using the Smart Search feature or by creating your own activities.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-004.png)

Then, select the activities that should be reported by all or only some of your entities. You can find out how to use the intelligent search feature here:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-005.jpeg)

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-006.jpeg)

Once you have created an activity, you can assign it to the entities included in the report.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-007.png)


### **Data Collection**

Once you have completed Step 1 (if you added default activities) and opened Step 2, you can start the data collection process.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-008.jpeg)

At this stage, you can also enter a message that will be visible to all recipients.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-009.png)

When you start data collection, you will see a representation of your organizational structure, limited to the entities you selected during the report creation process. If you need to make corrections, you can do so by clicking on "More Actions."

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-010.jpeg)

All your entities will now receive an email notification and can log into the system to add consumption data or their own activities. If an entity has not been assigned a manager, the data collection task for that entity will be assigned to you (the administrator).

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-011.png)


### **What Do Managers Receive During Data Collection?**

The managers assigned to the entities will receive an email and can log into Daato to add their activities.

Here’s how it works:

> Video: [HeyGen video player](https://app.heygen.com/embeds/7c2f0ffbee294d67853575d98dffc022)

First, your colleagues will see an empty table. By clicking "Add Activity," they can now add CO2-relevant activities.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-012.png)

To calculate the CO2 emissions of your actions as a company, you or the managers of the respective entities in your organization must enter or upload your activities on our platform. Daato then automatically multiplies these by emission factors to calculate the emissions of the activity.

To add activities, click on "Add activity". There are then three options:

**Smart search**

If you select "Add with smart search", a pop-up window will open. Using our "Smart Search" you can then search for exactly the activity that is relevant to you and further filter the search results using the advanced search options. Daato then suggests relevant emission factors.

This is how it works:

Click on Add activity:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-013.png)

Describe activity (in German or English):

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-014.png)

Option to use the advanced search options, e.g. sector, category, region, unit:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-015.png)

Select the activity:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-016.png)

Enter consumption/value, scope and unit (e.g. 25km journey by car):

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-017.png)

You will then receive the calculated emissions in kg CO2 eq:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-018.png)

**Add your own activity**

If you want to enter activities for which you already have an emission factor, for example from an electricity bill with a specified emission factor, proceed as follows:

Click on "Add your own activity".

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-019.png)

Describe activity, select measurement type, enter value, select unit, enter emission factor:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-020.png)

Enter date, document tag and comments if necessary:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-021.png)

This is what it looks like when an activity has been entered:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-022.jpeg)

**Import data**

In addition to the options mentioned, you can also upload activities directly to Daato, with or without an emission factor. To do this, first click on "Import file":

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-023.png)

You can now download a template in which you can enter data and then upload the document again.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-024.png)

The document works as follows:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-025.jpeg)

There is only one mandatory entry, namely the name of the activity; the remaining activities can, but do not have to, be entered in order to make the upload possible.

If you already have activities, possibly with your own emission factors, you can fill them all in and upload them.

If, however, you do not have your own emission factors and want to use Daato's emission factor database, download the list of activities, search for the relevant activities, enter them in your list, add the relevant values and upload them again.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-026.png)


### **Aggregating Data**

Here’s how the data is aggregated:

> Video: [HeyGen video player](https://app.heygen.com/embeds/9b3583a424c249b2bb37c5afe5125594)

Once the units have added their activities, they click on "Submit Data."

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-027.png)

The data is then aggregated to the next higher level in the organizational structure. When you click on the next higher unit, you’ll see a page with a dashboard, a summary of the data, and the ability to add more data at this level.

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-028.png)

Dashboard:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-029.png)

Summary of the data, per scope and activity:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-030.png)

Own data collection for this unit:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-031.png)


### **Analyzing Collected Data**

The data collected at the entity level will be aggregated at the next higher level and, ultimately, at the group level. It can also be analyzed there by, for example, clicking on the next higher unit or the "Analysis" menu.


### Analysis Dashboard

In the "Analysis" menu, you’ll see a dashboard where you can analyze total emissions as well as emissions in the different GHG protocol scopes for your entire company or individual entities. At the top of the page, you can select the CO2 report you want to analyze and compare the data collected there with another report.


> Video: [HeyGen video player](https://app.heygen.com/embeds/c1131ccace564dccac2ede3b21ef5a65)

Here’s how the dashboard looks:

![Image](../../99-source-freshdesk/assets/articles/103000304369/image-032.png)

### How to get started with the new CO2-footprinting workflow

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000362076-how-to-get-started-with-the-new-co2-footprinting-workflow](https://daato.freshdesk.com/en/support/solutions/articles/103000362076-how-to-get-started-with-the-new-co2-footprinting-workflow)

The EQS Sustainability Cockpit has introduced a redesigned CO₂ reporting workflow that makes carbon footprint reporting more intuitive and efficient. We've created comprehensive tutorials to guide you through every aspect of the new system, from creating your first report to generating final compliance documentation.


## *What's New?*

The previous "Data collection" area has been transformed into a streamlined "Reports" section with a clear four-step workflow designed around GHG Protocol requirements. This approach simplifies the reporting process while maintaining full compliance with emission scope standards.

> Video: [Embedded video](https://www.loom.com/embed/1b92514ec5c84429804f1e5c191177c8?sid=1ff3b8b7-a73d-478c-b5d4-07fe4f6cc649)


## *Getting Started*

**Creating Your First Report** Learn how to set up a new carbon footprint report in the redesigned system. This covers accessing the new Reports section, setting up reporting periods, and using the "Copy values from existing report" feature to streamline your setup process.

> Video: [Embedded video](https://www.loom.com/embed/43e653ae10d74958be5dd78bf7886894?sid=987f3269-963e-4d95-bb1d-cbab9715835e)


## *Step-by-Step Guides*

**Step 1: Assigning Scopes** Configure which emission scopes each entity in your organization should report on. Learn how to toggle scopes on and off for individual entities, ensuring that subsidiaries only see the scopes relevant to their operations. This focused approach makes the data entry process much clearer for everyone involved.

> Video: [Embedded video](https://www.loom.com/embed/15b580f7aff0424197cddab830f21a86?sid=c68b43f3-b414-41f1-bcbc-3597eb873a1f)

**Step 2: Assigning Activities** Define the specific activities your entities will report data on. Choose between bulk Excel uploads for efficiency or manual assignment for precision. See how to use your company's internal terminology for activities and work with AI-based emission factor suggestions. Also covers setting up Market-based versus Location-based emissions for Scope 2 reporting.

> Video: [Embedded video](https://www.loom.com/embed/921bf24ca5604d7a93629e3fa974909e?sid=865723e0-c048-438d-b10c-f4cc4fa66c45)

> Video: [Embedded video](https://www.loom.com/embed/b648724eab814871905fc7dddc744eb2?sid=41481de3-7293-4071-a073-19bb9641fff5)

**Step 3: Collecting Data** Monitor and manage data collection progress across your entire organization with the new oversight tools. Navigate the organization-wide progress view, understand accuracy scores and data quality metrics, and drill down into individual entity submissions. You can also edit activities and emission factors during the collection process if needed.

> Video: [Embedded video](https://www.loom.com/embed/30b836e397ea4f1f918b0edcdf926add?sid=8cb4d5c4-ab87-4fdc-a8f6-2b4125bbb3da)

> Video: [Embedded video](https://www.loom.com/embed/8109e6b013a540608ca9eee1c6ad8f9c?sid=4b3eef6d-2ee1-4f59-ad48-020b4ccff7cb)

**Step 4: Reviewing Data** Complete your final review and verification process before generating official reports. This covers the structured data review methodology, final accuracy checks, and preparation for official reporting and certifications. It's your final checkpoint to ensure everything is accurate and audit-ready.

*[/]*


## *How to Use This Guide*

Follow the step-by-step guides in order as you work through your actual report, and refer back to specific sections as needed during your reporting process.

For those who prefer written instructions, we also have a detailed [step by step written guide](https://daato.freshdesk.com/a/solutions/articles/103000356756?lang=en&portalId=103000032680) that covers the same workflow with screenshots and detailed explanations. Additionally, our helpdesk contains articles addressing specific issues and advanced features you might encounter during your reporting process.

Each tutorial includes practical examples and common scenarios to help you apply the concepts to your specific organizational structure. After completing this guide, you'll be fully equipped to set up efficient CO₂ reporting structures, assign appropriate scopes and activities, monitor data collection progress, and generate accurate GHG Protocol-compliant reports.

If you encounter any challenges not covered here, please contact our Customer Success team for personalized assistance.

### Welcome to the new CO2 workflow

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000356756-welcome-to-the-new-co2-workflow](https://daato.freshdesk.com/en/support/solutions/articles/103000356756-welcome-to-the-new-co2-workflow)

After creating a new report, you’ll notice we've introduced a streamlined four-step workflow:

1. Assigning Scopes
2. Assigning Activities
3. Collecting Data
4. Reviewing Data

All steps are optional and fully adjustable according to your company structure and specific operational needs. This workflow has been specifically designed around the three GHG emission scopes (Scope 1, Scope 2, and Scope 3) for clearer and simpler reporting.


## Step 1: Assigning Scopes

**Main Goal:** To limit the visibility of scopes for your entities, making the process clearer and more manageable.


### *How it Works:*

By default, all scopes (Scope 1, Scope 2, Scope 3) are enabled for all your entities.

![Image](../../99-source-freshdesk/assets/articles/103000356756/image-001.png)

You now have the option to individually toggle on or off each scope for each entity:

- Navigate to Reports → select your report → Assign scopes.
- Expand each scope category (e.g., "Stationary combustion – Scope 1.1").
- Toggle Yes or No for each entity to specify if they should report on this scope.

![Image](../../99-source-freshdesk/assets/articles/103000356756/image-002.png)

Turning off a scope ensures:

- Your subsidiaries (entities that receive data requests) will only see scopes enabled for them.
- Emission factors suggested will be specifically relevant to enabled scopes.
- The overall data entry process becomes simplified and streamlined, helping entities focus on relevant data points.

After assigning the scopes:

- Click Complete step to lock in your selections and proceed.
- You can always revisit and adjust scope assignments as needed.

Step 2 of the new CO₂ reporting workflow allows Module Managers to pre-define specific activities for their entities, ensuring a structured, consistent, and simplified data collection process.


## Step 2: Assigning Activities

**Main Goal:** To clearly define the exact activities that your entities should report data on.

In this step, you’ll specify activities (e.g., electricity usage, heating, water consumption, waste generation) that your entities will report. You can use this to align reporting precisely with your company’s operations and internal terminology, rather than predefined database terms.


---


### *How It Works:*

Similar to Step 1, activities are grouped by scope (Scope 1, Scope 2, Scope 3), clearly organizing the reporting structure.

There are two ways to add activities:

![Image](../../99-source-freshdesk/assets/articles/103000356756/image-003.png)

1. **Global Excel Upload (recommended for bulk activity assignment):**

   - Download the provided global Excel template.
   - Add activities and specify the entities associated with each activity.
   - Upload it directly in the tool. The system will automatically distribute activities into appropriate scopes and entities.
2. **Manual Assignment (recommended for individual activities):**

   - Click **"Assign activity" → "Assign manually"**.
   - Follow these 4 quick steps:


---


### *Manual Assignment Steps:*

**Sub-step 1: Assign Activity**

- Freely name your activity according to your company’s terminology (e.g., as used in accounting or internal reports).
- For Scope 2, choose between Market-based and/or Location-based emissions, or delegate this selection to the entity managers.
  (This ensures a GHG Protocol-compliant report with clearly split Scope 2 emissions.)

  ![Image](../../99-source-freshdesk/assets/articles/103000356756/image-004.png)

**Sub-step 2: Select Emission Factors**

- Match your named activity to appropriate emission factors from the database.
- The tool provides AI-based suggestions based on your activity name and selected sub-scope. Accept or dismiss suggestions as you prefer.
- You can select multiple emission factors per activity. Entities later choose the most applicable one when entering data.

**Sub-step 3: Define Reporting Entities**

- Specify which entities should report on this activity. Assign to all entities or just select specific ones based on relevance.

**Sub-step 4: Review & Permissions**

- Review all the assigned information carefully.
- Additionally, Module Managers can grant permissions to Entity Managers, enabling them to select or create emission factors for their assigned activities.


## Step 3: Collecting Data

**Main Goal:** Provide a comprehensive overview of emissions data collection across your entire organisation.

In Step 3, you'll see a structured view of how your entities are progressing with data entry. This step delivers an organized breakdown by individual entities and the associated emissions, fully compliant with GHG Protocol requirements.


### *Key Features:*

- **Organisation-wide View:** Easily track data collection progress by each entity, enabling quick identification of completed or pending submissions.

  ![Image](../../99-source-freshdesk/assets/articles/103000356756/image-005.png)
- **Detailed Entity View:** Drill down into each entity to review specific emissions data.
- **Accuracy Scores:** Each data point includes an accuracy score, calculated using Climatiq’s data quality metrics combined with company-specific information. This feature was highly requested by our customers to enhance data reliability and audit readiness.
- **Data Summary Section:** Provides a familiar top-down overview, summarising all data entered across your organisation.

  ![Image](../../99-source-freshdesk/assets/articles/103000356756/image-006.png)
- **Activity Editing:** Easily edit and correct activities or emission factors directly within this view, ensuring accuracy before final reporting.

  ![Image](../../99-source-freshdesk/assets/articles/103000356756/image-007.png)


## Step 4: Reviewing Data

**Main Goal:** Final review and verification of collected data in clear, organised clusters.

Step 4 is your final checkpoint, offering a structured view of your organisation’s emissions data. This top-down perspective ensures you have complete oversight before generating official reports or certifications.

![Image](../../99-source-freshdesk/assets/articles/103000356756/image-008.png)

We hope you find our new CO₂ reporting workflow intuitive and effective in streamlining your sustainability reporting process. Should you encounter any challenges or have questions regarding the new workflow, please don't hesitate to reach out to our dedicated Customer Success team, we’re here to support you every step of the way.
