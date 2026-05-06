---
title: "Climatiq Data Sources in the CO₂-Footprinting Module"
source_url: "https://daato.freshdesk.com/en/support/solutions/articles/103000355103-climatiq-data-sources-in-the-co%E2%82%82-footprinting-module"
article_id: "103000355103"
category: "CO2 Footprint"
folder: "Emission factors"
breadcrumbs: ["CO2 Footprint", "Emission factors"]
modified: "Fri, 6 Feb at 11:01 AM"
fetched_at: "2026-05-05T10:42:47+02:00"
---

# Climatiq Data Sources in the CO₂-Footprinting Module

Source: [https://daato.freshdesk.com/en/support/solutions/articles/103000355103-climatiq-data-sources-in-the-co%E2%82%82-footprinting-module](https://daato.freshdesk.com/en/support/solutions/articles/103000355103-climatiq-data-sources-in-the-co%E2%82%82-footprinting-module)

Path: CO2 Footprint > Emission factors

Climatiq supplies the emission-factor engine that sits behind our calculations. The service pulls together thousands of factors from many respected organisations into one clean database. Below you will find three things:

1. The sources that come with every account
2. The premium libraries that need an extra license
3. How often Climatiq refreshes its data


### **1. Sources that load automatically**

The following collections are available in the module out of the box. They cover most Scope 1, 2, and 3 needs.

| Group | Typical coverage | Main geography* |
| --- | --- | --- |
| **BEIS / DEFRA (UK Government)** | Fuels, power, travel, waste | Global, United Kingdom |
| **EPA (United States)** | Fuels, refrigeration, waste | United States |
| **IPCC** | Core combustion factors | Global |
| **EXIOBASE** | Spend-based supply-chain factors | Global |
| **Circular Ecology** | Construction materials, energy | Global |
| **WRAP** | Food and drink supply chains | Europe |
| **Market Economics Ltd** | Spend-based factors | New Zealand |
| **OpenIO-Canada** | Input-output supply chain | Canada |
| **MfE** | National factors | New Zealand |
| **AIB Residual Mix** | Market-based electricity | Europe |
| **GLEC** | Freight and logistics | Global |
| **Climate TRACE** | Satellite facility factors | Global |
| **ADEME (incl. Agribalyse)** | Energy, transport, food | France |
| **GHG Protocol** | Common activity factors | Global |
| **CBAM, SEFR, GEMIS, OEKOBAUDAT, NVE, DISER, EEI, DEWA, CT, EEA, Government of Canada, UBA, EPPO, HKEI, EMA, CLP Group, CO₂ Emissiefactoren, Netherlands Enterprise Agency, UNECE, STC-Nestra, PCAF, CCF** | Sector or country specific factors | Multiple regions |

*Where “Global” is shown, the source provides either average world values or a large multi-country spread.


### **2. Premium sources that need an extra license**

| Library | Why it costs extra | Typical use |
| --- | --- | --- |
| **Ecoinvent** | Commercial life-cycle inventory with more than 40000 processes | Product carbon footprints, detailed supply chains |
| **IEA Electricity** | High-resolution electricity factors by country, year and production route | Market- or location-based Scope 2 reporting |

If you do not unlock these datasets the module will fall back to the best available public factors, for example BEIS or AIB for electricity.


### **3. Update cadence and version control**

- Climatiq issues **regular releases, usually every month**. Each release may add new factors, correct values, or enrich metadata.
- Major drops are numbered. For instance, **V21** pushed the total library beyond 190,000 factors.
- When a source owner publishes an erratum or new year of data, Climatiq updates the entry and logs the change in its public changelog.

Our module always queries the latest published version. Every activity record stores the factor value, the source name, the year, and the Climatiq data version so that auditors can reproduce the result.


### **4. What this means for you**

- **Wide coverage**. The default list already spans fuel, power, travel, freight, agriculture, construction, and more.
- **Upgrade path**. If you need deeper process detail or country-specific electricity, you can add Ecoinvent or IEA at any time without touching historical records.
- **Current data**. Monthly updates keep your calculations in step with the newest scientific and government releases.

With Climatiq handling the heavy lifting on data sourcing and maintenance, you can focus on collecting good activity data and acting on the insights.


### ![Image](../../../assets/articles/103000355103/image-001.png)

**Why do I see emission factors that no longer exist in Climatiq?**
In some cases, emission factors may be displayed in our product that no longer exist in the current Climatiq database. This behavior typically occurs when an emission factor was used in an older CO₂ workflow.

**Why does this happen?**

- Emission factors that were previously imported and used are retained in the system for reasons of historical consistency and traceability.
- Even if Climatiq later removes an emission factor or a related unit, we do not delete this data from our database.

**Example: Deprecated units (e.g. *person-night*)**
The unit *person-night* may no longer be available in Climatiq today.
However, it can still appear in the emission factor filters if it was previously used in your instance.

**Handling of deleted Climatiq emission factors**
We do not delete emission factors when they are removed from Climatiq.
This ensures that historical calculations remain consistent, auditable, and reproducible.
