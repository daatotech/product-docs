---
title: "Units"
module: "CO2 Footprint"
flow: "Data Model"
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/old-flow/103000355089-working-with-units-in-the-co2-footprinting-module.md"
---

# Units

## Purpose

Canonical product-behavior page for Units. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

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

- [Working With Units in the CO₂-Footprinting Module](../../99-source-freshdesk/content/co2-footprint/old-flow/103000355089-working-with-units-in-the-co2-footprinting-module.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### Working With Units in the CO₂-Footprinting Module

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000355089-working-with-units-in-the-co%E2%82%82-footprinting-module](https://daato.freshdesk.com/en/support/solutions/articles/103000355089-working-with-units-in-the-co%E2%82%82-footprinting-module)

### *(How our tool handles conversions, why some fields never convert, and the “base-unit” logic behind the scenes)*

Whether you enter data **manually** or use the **Smart Search** workflow, the CO₂-Footprinting module follows the same logic for units and conversions.

1. **Choose a Measurement Type**

   - In manual mode you open the *Add Activity* dialog and select the type from a long list.
   - In Smart Search the tool pre-selects the type that matches the emission factor you picked, but you can still change it if needed.

     ![Image](../../99-source-freshdesk/assets/articles/103000355089/image-001.png)
2. **Pick a Unit**

   - The Unit drop-down shows only the units that belong to the chosen type, preventing mix-ups.
   - Behind the scenes each type has one **base unit** (conversion value = 1). All other units convert back to this reference before emissions are calculated.
   - Monetary and plain numeric fields never convert; the amount you enter is stored exactly as typed.

     ![Image](../../99-source-freshdesk/assets/articles/103000355089/image-002.png)

With this structure: eleven measurement types, a clear base unit for each, and context-aware unit lists, you can capture activity data in the units your teams already use while the tool maintains consistent, audit-ready conversions in the background.


### 1. Why the Module Converts Units

- **Flexibility for data owners**. Facility teams think in kilowatt-hours, fleet managers in litres, suppliers in pounds or tonnes.
- **Consistency for calculations**. Behind the scenes every figure is translated into a single base unit so emission factors apply correctly and dashboards line up.
- **Audit-ready transparency**. The conversion factor for each unit is stored next to the raw number so reviewers can trace an emission back to the original metre reading, invoice or purchase order.


---


### 2. How the Conversion Engine Works

| Step | What happens | Example |
| --- | --- | --- |
| **1. Detect the type** | Each data field is tagged (Mass, Time, Energy and so on). | A fuel line item is tagged **Mass**. |
| **2. Identify the base unit** | Every type has one reference unit where **conversion_value = 1**. | For Mass the base is **kilogram (kg)**. |
| **3. Apply the factor** | Incoming value × conversion_value gives the base-unit value. | **2 tonnes × 1 000 = 2 000 kg** |
| **4. Pass to emission factor** | The footprint engine multiplies the base-unit number by the appropriate factor (kg → kg CO₂e). | 2 000 kg × 3.17 kg CO₂e per kg fuel = 6.34 t CO₂e |

**``` Note. Monetary and generic numeric fields never convert because no base unit is needed. ```**


---


### 3. Conversion Families We Support

Below are the main families of convertible units, their base unit, and a few popular alternatives available in the drop-down. The list is not exhaustive but it covers 95 percent of typical CO₂ data entries.

| Type (family) | Base unit (conversion = 1) | Common alternatives and factors (to base) |
| --- | --- | --- |
| **Time** | **second (s)** | min = 60, **h = 3 600**, day = 86 400, month ≈ 2 629 800, year ≈ 31 557 600 |
| **Mass** | **kilogram (kg)** | g = 0.001, tonne = 1 000, lb ≈ 0.4536, oz ≈ 0.02835 |
| **Volume** | **litre (l)** | m³ = 1 000, gallon ≈ 3.785, barrel (oil) ≈ 158.99 |
| **Length** | **metre (m)** | mm = 0.001, km = 1 000, inch ≈ 0.0254, mile ≈ 1 609.34 |
| **Surface area** | **square metre (m²)** | hectare = 10 000, acre ≈ 4 046.86, sqft ≈ 0.0929 |
| **Weight over distance** | **tonne-kilometre** | ton-mile ≈ 1.45997 |
| **Energy** | **watt-hour (Wh)** | kWh = 1 000, MWh = 1 000 000, BTU ≈ 0.29307 Wh |
| **Power** | **watt (W)** | kW = 1 000, MW = 1 000 000, horsepower ≈ 745.7 W |
| **Temperature*** | **degree Celsius (°C)** | Kelvin, Fahrenheit and Rankine require an offset as well as a factor. The module applies the correct formula automatically. |

**Temperature converts only when needed for specific emission-factor look-ups, for example refrigerant leak calculations.*


---


### 4. What You Will See in the Interface

- **Drop-down lists**. When a field is convertible you will notice a unit selector like you see the one in the screenshot above. Converted units, for example *month* in a Time field, appear so you can enter values in a way that feels natural even if the base is *second*.
- **Zero friction**. Enter *150 MWh* or *540 GJ* and the tool handles the maths.
- **Transparent output**. In download or audit views you will see both the original entry and the base-unit value along with the conversion factor used.


---


### 5. Tips for Accurate Data Entry

1. **Pick the unit you know best**; less manual conversion means fewer typos.
2. **Watch prefixes** (k, M, G); 1 MWh equals 1 000 kWh, not one million.
3. **Use primary data** where possible, such as kWh from the bill, to avoid rounding errors from double conversions.
4. **Remember non-convertible fields**: currency and plain numbers stay exactly as typed.


---


### 6. Need a Unit That Is Not Listed?

Our library already covers most engineering and sustainability standards. If your data source outputs a unit you cannot find, contact support. We regularly expand the catalogue and push updates without affecting past reports.


---

**Bottom line**. Unit conversion happens quietly in the background so you can focus on collecting high-quality activity data. Choose the units that make sense to your teams. The CO₂ module will do the heavy lifting and keep calculations consistent, transparent, and audit-ready. Please find the complete list [here](https://daatogmbh.sharepoint.com/sites/Sustainability/_layouts/15/doc.aspx?sourcedoc={d053a1fa-a5c3-4807-8b37-5cf3f0a53a83}&action=edit).


  Attachments (1)


    [xlsx Unit_Conversion.xlsx 18.6 KB](https://daato.freshdesk.com/helpdesk/attachments/103219620606)
