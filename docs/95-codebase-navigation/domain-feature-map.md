# Domain Feature Map

Use this file to jump from product documentation areas to implementation areas.

## Platform

Product areas:

- access, login, roles, user management.
- organization model, reporting structure, entities, hierarchy levels.
- data requests, contributors, request review, reminder settings.
- imports, exports, uploads, email settings.

Frontend entry points:

- `apps/frontend/src/main.tsx`: `/requests`, `/contributors`, `/profile`, `/email-settings`, `/reportingStructure`, `/user`, `/reports`.
- `apps/frontend/src/app/routes/Requests`
- `apps/frontend/src/app/routes/Contributors`
- `apps/frontend/src/app/routes/Profile`
- `apps/frontend/src/app/routes/ReportingStructure`
- `apps/frontend/src/app/routes/User.tsx`
- `apps/frontend/src/app/routes/Reports`
- shared blocks: `apps/frontend/src/components/Blocks`, `components/Drawer`, `components/ReportModal`.

API entry points:

- `apps/api/src/app/users`
- `apps/api/src/app/organizations`
- `apps/api/src/app/reporting-structure`
- `apps/api/src/app/request`
- `apps/api/src/app/reports`
- `apps/api/src/app/data-collection-workflows`
- `apps/api/src/app/workflows`
- `apps/api/src/app/mail`
- `apps/api/src/app/uploads`
- `apps/api/src/app/audit`

Shared models/helpers:

- `libs/model/src/users`
- `libs/model/src/organization`
- `libs/model/src/reporting-structure`
- `libs/model/src/request`
- `libs/model/src/reports`
- `libs/model/src/data-collection-workflows`
- `libs/model/src/workflows`
- `libs/helpers/src/lib/permissions.ts`
- `libs/helpers/src/lib/module-workflow-path.ts`
- `libs/helpers/src/lib/report-types.ts`

Core touchpoints:

- client metadata, modules, features, frameworks, role metadata.
- `apps/core/src/client`
- `apps/core/src/module`
- `apps/core/src/app/feature`
- `apps/core/src/framework`

## ESRS

Product areas:

- ESRS launchpad.
- double materiality assessment.
- stakeholder management and surveys.
- IRO identification and assessment.
- ESRS reporting and data collection.
- gap analysis.
- analytics and targets.
- ESRS settings, datapoint definitions, reporting thresholds.

Frontend entry points:

- route base: `/modules/esrs`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/v3flow`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/v3ReportingFlow`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/GapAnalysis`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Settings`
- `apps/frontend/src/app/routes/Modules/materialityAnalysis/Analytics`
- `apps/frontend/src/context/ESRSV3.tsx`
- ESRS drawers/modals under `components/Drawer/customDrawers/materialityAnalysis` and `components/Modals/ESRS`.

API entry points:

- `apps/api/src/app/esrs/double-materiality`
- `apps/api/src/app/esrs/dm-value-chain`
- `apps/api/src/app/esrs/stakeholder`
- `apps/api/src/app/esrs/disclosure-reporting`
- `apps/api/src/app/esrs/esrs-module-settings`
- `apps/api/src/app/esrs/esrs-analytics`
- `apps/api/src/app/esrs/esrs-version`
- `apps/api/src/app/generate`
- cross-module: `request`, `reports`, `data-collection-workflows`, `workflows`.

Shared models/helpers:

- `libs/model/src/esrs`
- `libs/model/src/workflows/esrsWorkflow.ts`
- `libs/model/src/workflows/doubleMateriality.ts`
- `libs/helpers/src/lib/esrs-*`
- `libs/helpers/src/lib/global-configs.ts`
- `libs/helpers/src/lib/permissions.ts`

Core touchpoints:

- `apps/core/src/global/global.controller.ts`
- global keys: `esrs-settings`, `esrs-datapoint-definitions`, `esrs-dm-iro`, `esrs-dp-exclusion-rules`, `esrs-disclosure-settings`, `esrs-guidance`.
- Core seed data: `apps/core/src/migrations-data/esrs-*.json`.
- API sync: `apps/api/src/app/core` and `apps/api/src/app/config`.

Migration search terms:

- `esrs`
- `double-materiality`
- `datapoint`
- `disclosure`
- `simplified`
- `iro`
- `gap-analysis`

## CO2 Footprint

Product areas:

- CO2 launchpad and dashboard.
- report creation.
- scope assignment.
- activity assignment and data collection.
- review, aggregation, exports.
- emission factors and custom/missing factors.
- legacy CO2 workflow.

Frontend entry points:

- route base: `/modules/decarbonization`
- `apps/frontend/src/app/routes/Modules/decarbonization`
- `apps/frontend/src/app/routes/Modules/decarbonization/Reports/v2`
- `apps/frontend/src/app/routes/Modules/decarbonization/EmissionFactors`
- `apps/frontend/src/components/modules/decarbonization`
- contexts: `DecarbonizationV2`, `Decarbonization/GroupManagerContext`, `Decarbonization/SubsidiaryMetadataContext`.

API entry points:

- `apps/api/src/app/decarbonisation-v2`: current flow.
- `apps/api/src/app/decarbonisation`: legacy flow.
- `apps/api/src/app/emission-factors`
- `apps/api/src/app/measurement-types`
- cross-module: `reporting-structure`, `request`, `reports`, `workflows`, `uploads`.

Shared models/helpers:

- `libs/model/src/decarbonisation-v2`
- `libs/model/src/decarbonisation`
- `libs/model/src/emission-factors`
- `libs/model/src/measurement-types`
- `libs/model/src/workflows/decarb.ts`
- `libs/helpers/src/lib/emission-dashboard.ts`
- `libs/helpers/src/lib/emission-factor-generate-translation-key.ts`

Core touchpoints:

- configs/frameworks may define report/questionnaire structures and available modules.
- check `apps/api/src/app/core` and `apps/api/src/app/config` when activity categories/scopes come from config.

Migration search terms:

- `co2`
- `decarb`
- `decarbonisation`
- `emission-factor`
- `scope`
- `activity`
- `unit`

## Reduction Planner

Product areas:

- reduction plan.
- target creation and details.
- entity-level target views.
- scenarios, measures, carbon price.
- warnings and implementation tracking.

Frontend entry points:

- route base: `/modules/decarbonization/reductionPlanner`
- `apps/frontend/src/app/routes/Modules/decarbonization/reductionPlanner`
- `apps/frontend/src/components/modules/decarbonization/reductionPlan`
- modal components under `apps/frontend/src/components/Modals/Decarbonization/ReductionPlanner`.

API entry points:

- `apps/api/src/app/reduction-plan/plan`
- `apps/api/src/app/reduction-plan/target`
- `apps/api/src/app/reduction-plan/scenario`
- `apps/api/src/app/reduction-plan/measure`
- `apps/api/src/app/reduction-plan/carbon-price`
- cross-module: `decarbonisation-v2`, `reporting-structure`, events under `common/events`.

Shared models/helpers:

- `libs/model/src/decarbonisation-v2/reduction-plan.ts`
- `libs/helpers/src/lib/permissions.ts`

Migration search terms:

- `reduction-plan`
- `target`
- `scenario`
- `measure`
- `carbon-price`

## EU Taxonomy

Product areas:

- report creation.
- eligibility assessment.
- data collection setup.
- accounting standards and financial data.
- alignment assessment.
- minimum safeguards.
- analytics/reporting.

Frontend entry points:

- route base: `/modules/euTaxonomy`
- `apps/frontend/src/app/routes/Modules/euTaxonomy`
- `apps/frontend/src/context/EuTaxonomy/TaxonomyContext.tsx`
- `apps/frontend/src/context/TaxonomyV2.tsx`
- EU Taxonomy drawers/modals under `components/Drawer/customDrawers/euTaxonomy` and `components/Modals`.

API entry points:

- `apps/api/src/app/eu-taxonomy/taxonomy`
- `apps/api/src/app/eu-taxonomy/eu-taxonomy-transaction`
- `apps/api/src/app/eu-taxonomy/eu-taxonomy-financial-information`
- `apps/api/src/app/eu-taxonomy/eu-taxonomy-project-group`
- `apps/api/src/app/eu-taxonomy/eu-taxonomy-account-standard`
- `apps/api/src/app/eu-taxonomy/eu-taxonomy-industry-code-standard`
- cross-module: `workflows`, `data-collection-workflows`, `request`, `uploads`.

Shared models/helpers:

- `libs/model/src/taxonomy`
- `libs/model/src/workflows/eu-tax.ts`
- `libs/helpers/src/lib/nace.ts`

Core touchpoints:

- `apps/core/src/global/global.controller.ts`
- global key: `eu-taxonomy-evaluations`.

Migration search terms:

- `taxonomy`
- `eu-tax`
- `alignment`
- `financial`
- `account-standard`
- `industry-code`

## Supply Chain Sustainability

Product areas:

- supplier repository.
- supplier profile.
- import/export suppliers.
- risk dashboard.
- abstract and concrete risk assessment.
- self-assessment questionnaire.
- preventative measures.
- remedial actions.
- code of conduct.
- incidents and grievance mechanism.
- BAFA/LkSG compliance.

Frontend entry points:

- route base: `/modules/supplyChain`
- `apps/frontend/src/app/routes/Modules/supplyChainRiskManagement`
- `apps/frontend/src/app/routes/Modules/supplyChainRiskManagement/SuppliersRepository`
- `apps/frontend/src/app/routes/Modules/supplyChainRiskManagement/Incidents`
- `apps/frontend/src/app/routes/Modules/supplyChainRiskManagement/Settings`
- `apps/frontend/src/context/supplyChain`
- `apps/frontend/src/components/modules/supplyChain`
- SCS drawers/modals under `components/Drawer/customDrawers/supplyChainRiskManagement` and supplier/request modals.

API entry points:

- `apps/api/src/app/suppliers`
- `apps/api/src/app/risk`
- `apps/api/src/app/incidents`
- `apps/api/src/app/own-bussiness`
- `apps/api/src/app/bulk-job`
- cross-module: `request`, `mail`, `uploads`, `core-rest-bridge`.

Shared models/helpers:

- `libs/model/src/suppliers`
- `libs/model/src/risk`
- `libs/model/src/incidents`
- `libs/model/src/own-bussiness`
- `libs/model/src/code-of-conduct`
- `libs/helpers/src/lib/scs-*`
- `libs/helpers/src/lib/supplier-*`

Core touchpoints:

- `apps/core/src/global/global.controller.ts`
- global key: `risks`.
- CURE bridge: `apps/core/src/cure`, `apps/api/src/app/core/core-rest-bridge.service.ts`.

Migration search terms:

- `supplier`
- `risk`
- `saq`
- `coc`
- `incident`
- `grievance`
- `ownbusiness`
- `own-bussiness`
- `lksg`

## VSME

Product areas:

- VSME launchpad.
- Basic and Comprehensive module reporting.
- sustainability profile settings.
- public sustainability profile.
- data collection and report writing.
- analytics and targets.

Frontend entry points:

- route base: `/modules/vsme`
- public routes: `/sustainability-profile`, `/sustainability-profile/:reportID/*`
- `apps/frontend/src/app/routes/Modules/vsme`
- VSME reuses some ESRS reporting components with a VSME parent/context.

API entry points:

- `apps/api/src/app/vsme/reporting`
- `apps/api/src/app/vsme/settings`
- `apps/api/src/app/vsme/vsme-analytics`
- `apps/api/src/app/generate`
- cross-module: `data-collection-workflows`, `workflows`, `request`, `reports`.

Shared models/helpers:

- `libs/model/src/vsme`
- `libs/model/src/workflows/vsmeWorkflow.ts`
- `libs/helpers/src/lib/vsme-dashboard.ts`

Core touchpoints:

- `apps/core/src/global/global.controller.ts`
- global keys:
  - `vsme-basic-datapoint-definitions`
  - `vsme-basic-comprehensive-datapoint-definitions`
  - `vsme-basic-disclosure-settings`
  - `vsme-basic-comprehensive-disclosure-settings`

Migration search terms:

- `vsme`
- `sustainability-profile`
- `datapoint`
- `questionnaire`

## Custom Reporting And ESG

Product areas:

- custom KPI category management.
- custom data collection.
- legacy ESG data collection and client reporting.

Frontend entry points:

- `/modules/customReporting/dataCollection`
- `/modules/customReporting/kpiCategories`
- `/modules/esg`
- `/modules/clientsReporting`
- `/modules/yourReports`
- `apps/frontend/src/app/routes/Modules/customReporting`
- `apps/frontend/src/app/routes/Modules/EsgDataCollection`
- `apps/frontend/src/app/routes/Modules/clientsReporting`

API entry points:

- `apps/api/src/app/custom-reporting/custom-data-collection`
- `apps/api/src/app/custom-reporting/kpis`
- `apps/api/src/app/esg`
- `apps/api/src/app/consulting-client`

Shared models/helpers:

- `libs/model/src/custom-reportings`
- `libs/model/src/esg`
- `libs/model/src/consulting-clients`
