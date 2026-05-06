# Frontend Navigation

Frontend source: `apps/frontend/src`

## Runtime Shape

The frontend is a React SPA. The route tree is centralized in `apps/frontend/src/main.tsx`. The authenticated app shell is in `apps/frontend/src/app/app.tsx`.

Key files:

- `main.tsx`: imports all route components, initializes i18n, declares `ProtectedRoute`, defines module route tree, wraps module routes in context providers.
- `app/app.tsx`: authenticated layout, module navigation, vertical navigation, action bar, global drawers, toasts, inactivity tracker, common providers.
- `hooks/useApi.ts`: API request wrapper with Keycloak token refresh and route-change cancellation for GET requests.
- `constants.ts`: derives `baseURL` from `NX_API_URL` or by mapping frontend host to API host; derives Keycloak `realm` from `NX_KC_ORGANIZATION` or subdomain.
- `context/KeycloakContext.tsx` and `hooks/useKeycloak.ts`: auth state, token, roles, permissions.

## Translations

The user-facing translation source is managed outside this repo via Tolgee. In the current frontend code, runtime i18n uses `i18next` with fetch backend:

- default namespaces: `common`, `opinions`, `emissionFactors`.
- production translations: `/translations/{language}.json`.
- local development translations: `https://storage.daato.ai/translations/{language}.json`.
- emission factor translations: `{appOrigin}/ef-translations/{language}.json`.

The English export is available at `docs/92-translations/en.json` in this documentation repo. Resolve individual keys without loading the full file into context:

```bash
python3 tools/lookup_translation.py <translation.key>
```

When producing final feature documentation later, avoid relying on hard-coded text in components. Prefer the Tolgee export when a translation key exists.

## Route Map

Public routes:

- `/grievances/:subdomain`: grievance overview.
- `/grievances/form/:subdomain`: grievance form.
- `/sustainability-profile`: public VSME sustainability profile listing.
- `/sustainability-profile/:reportID/*`: public VSME sustainability profile details.
- `/requests-lp/:requestID/*`: external request landing page.

Authenticated cross-module routes:

- `/reports/:reportID/*`: universal report page.
- `/requests`: request overview.
- `/requests/:id/*`: universal request page.
- `/contributors`, `/contributors/:id`, `/contributors/external/:id`: contributor management.
- `/profile`, `/email-settings`: user profile and email settings.
- `/reportingStructure`: organization/entity hierarchy.
- `/user`: user administration.
- `/modules`: module launchpad.

Supply Chain Sustainability:

- base path: `/modules/supplyChain`
- main routes:
  - `/activityFeed`
  - `/suppliersRepository`
  - `/suppliersRepository/:supplierID/riskReport/riskPriority`
  - `/suppliersRepository/:supplierID/riskReport/abstractAssessment`
  - `/suppliersRepository/:supplierID/riskReport/selfAssessment`
  - `/suppliersRepository/:supplierID/riskReport/codeOfConduct`
  - `/suppliersRepository/:supplierID/incidents`
  - `/suppliersRepository/:supplierID/companyProfile`
  - `/suppliersRepository/:supplierID/mediaMonitoring`
  - `/suppliersRepository/:supplierID/dataRequests`
  - `/suppliersRepository/:supplierID/history`
  - `/suppliersRepository/:supplierID/guidance`
  - `/incidents`, `/incidents/:id`
  - `/lksgCompliance/*`
  - `/riskSettings`, `/riskAssessment`, `/grievance`, `/codeOfConduct`, `/ownBusinessManagement`, `/history`

CO2 Footprint and Reduction Planner:

- base path: `/modules/decarbonization`
- main routes:
  - `/`
  - `/groupEmissions`
  - `/reports`
  - `/reports/:reportID`
  - `/reports/:reportID/scopes/:scopeId/*`
  - `/reports/:reportID/activities/:scopeId/*`
  - `/reports/:reportID/activities/:scopeId/:subscopeId`
  - `/reports/:reportID/entity/:entityID/*`
  - `/emissionFactors`
  - `/reductionPlanner`
  - `/reductionPlanner/:reductionPlanId`
  - `/reductionPlanner/:reductionPlanId/:targetId`
  - `/reductionPlanner/:reductionPlanId/:targetId/:entityId`
  - `/reductionPlanner/:reductionPlanId/:targetId/:entityId/:scenarioId`

EU Taxonomy:

- base path: `/modules/euTaxonomy`
- main routes:
  - `/`
  - `/reports`
  - `/reports/:reportID`
  - `/reports/:reportID/dataCollectionSetup`
  - `/reports/:reportID/upload`
  - `/reports/:reportID/:entityID/alignment/:activityID`
  - `/reports/:reportID/:entityID/financialInformation/:activityID`
  - `/reports/:reportID/:entityID/mss/:activityID`
  - `/accountingStandards`

ESRS:

- base path: `/modules/esrs`
- main routes:
  - `/launchpad`
  - `/doubleMateriality`
  - `/doubleMateriality/:reportID`
  - `/doubleMateriality/:reportID/scope/:section`
  - `/doubleMateriality/:reportID/identifyIROs/:section`
  - `/doubleMateriality/:reportID/assessIROs/:section`
  - `/doubleMateriality/:reportID/assessIROs/:section/:assessmentReportId/:iroID`
  - `/reporting`
  - `/reporting/:reportID`
  - `/reporting/:reportID/:step/:section`
  - `/reporting/:reportID/:disclosureReportID`
  - `/reporting/:reportID/finalDisclosure/:disclosureID`
  - `/reporting/:reportID/workflow/:workflowID`
  - `/reporting/:reportID/workflow/:workflowID/entity/:entityID/*`
  - `/settings`
  - `/settings/definitions/doubleMateriality`
  - `/settings/reportingThreshold`
  - `/analytics`
  - `/gapAnalysis`
  - `/gapAnalysis/:reportID`
  - `/gapAnalysis/:reportID/:step/:section`

ESG and custom reporting:

- `/modules/esg`
- `/modules/esg/:workflowID`
- `/modules/esg/:workflowID/entity/:entityID/*`
- `/modules/customReporting/dataCollection`
- `/modules/customReporting/dataCollection/:dataCollectionID/*`
- `/modules/customReporting/kpiCategories`
- `/modules/customReporting/kpiCategories/:kpiCategoryID/*`

VSME:

- base path: `/modules/vsme`
- main routes:
  - `/launchpad`
  - `/reporting`
  - `/reporting/:reportID`
  - `/reporting/:reportID/:step/:section`
  - `/reporting/:reportID/finalDisclosure/:disclosureID`
  - `/reporting/:reportID/workflow/:workflowID`
  - `/reporting/:reportID/workflow/:workflowID/entity/:entityID/*`
  - `/settings`
  - `/settings/sustainabilityProfile`
  - `/analytics`

Consulting/client reporting:

- `/modules/clientsReporting/clients`
- `/modules/clientsReporting/clients/:clientID`
- `/modules/clientsReporting/clients/:clientID/:reportID/*`
- `/modules/clientsReporting/emissionFactors`
- `/modules/yourReports`
- `/modules/yourReports/:reportID/*`
- `/modules/yourReports/emission-factors`

## Permissions And Feature Flags

Route access is mostly controlled in `main.tsx` through:

- `ProtectedRoute`
- `Permission` from `@core/helpers`
- `ModuleNameShortName` from `@core/helpers`
- Keycloak roles/permissions from `useKeycloak`
- organization module availability from `CurrentOrganizationMetadataContext`
- Flagsmith feature flags:
  - `enable-full-esrs`
  - `enable-decarb-reduction-plan`

For any feature, trace route availability and permissions before documenting behaviour. The UI may hide or redirect entire flows depending on module availability, roles, entity manager access, and feature flags.

## Where Feature Components Live

Route pages:

- `app/routes/Modules/materialityAnalysis`: ESRS launchpad, double materiality, reporting, gap analysis, settings, analytics.
- `app/routes/Modules/decarbonization`: CO2 reports, emissions, emission factors, settings, reduction planner.
- `app/routes/Modules/euTaxonomy`: EU Taxonomy reports, upload, alignment, financial information, MSS, accounting standards.
- `app/routes/Modules/supplyChainRiskManagement`: supply chain dashboard, supplier repository, incidents, settings.
- `app/routes/Modules/vsme`: VSME launchpad, reporting, settings, analytics.
- `app/routes/Modules/EsgDataCollection`: legacy/custom ESG data collection.
- `app/routes/Modules/customReporting`: custom KPI categories and custom data collection.

Shared feature components:

- `components/Blocks`: report/questionnaire block rendering.
- `components/Drawer/customDrawers`: most edit/detail side-panel behaviour.
- `components/Modals`: create/edit/delete/status workflows.
- `components/modules/*`: module-specific reusable UI.
- `hooks/use*Excel*`: import/export behaviour.
- `context/*`: feature data loading and state shared between route pages.
