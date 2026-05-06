# Search Playbook

Run searches from `/Users/emiltomczuk/Projects/core`.

Use these globs unless intentionally searching generated/dependency output:

```bash
-g '!node_modules' -g '!dist' -g '!storybook-static' -g '!coverage'
```

## Start From A Product Feature

1. Identify the module and flow from the product wiki.
2. Search the frontend route/component names.
3. Search API calls from the route component, context providers, and hooks.
4. Search matching API controller route.
5. Follow controller -> service -> schema -> shared model.
6. Search Core configs if the feature is questionnaire/config driven.
7. Search migrations for historical behaviour and edge cases.

## Frontend Searches

Find a route:

```bash
rg -n "path='reporting|path='doubleMateriality|path='reductionPlanner" apps/frontend/src/main.tsx
```

Find imported route component:

```bash
rg -n "import .*Reporting|import .*ReductionPlanner|import .*Taxonomy" apps/frontend/src/main.tsx
```

Find API calls in a feature folder:

```bash
rg -n "useApi\\(|request\\(|url:|method:" apps/frontend/src/app/routes/Modules/materialityAnalysis
```

Find shared state for a feature:

```bash
rg -n "createContext|Provider|useContext" apps/frontend/src/context apps/frontend/src/app/routes/Modules/materialityAnalysis
```

Find permissions and feature flags:

```bash
rg -n "Permission\\.|ModuleNameShortName|hasFeature\\(" apps/frontend/src libs/helpers/src
```

Find translation keys after Tolgee export is added:

```bash
rg -n "t\\(|i18nKey=|Trans" apps/frontend/src/app/routes apps/frontend/src/components
```

Resolve exact translation keys from `/Users/emiltomczuk/Projects/daato-docs`:

```bash
python3 tools/lookup_translation.py about
python3 tools/lookup_translation.py accepted abbreviation.forExample --format json
```

Search the large English translation export without dumping it:

```bash
python3 tools/lookup_translation.py --prefix actionConfirmationModal --limit 10
python3 tools/lookup_translation.py --contains datapoint --value-contains required --limit 20
```

## API Searches

List controller base paths:

```bash
rg -n "@Controller\\(" apps/api/src/app -g '*controller.ts'
```

Find endpoint methods in a domain:

```bash
rg -n "@Get\\(|@Post\\(|@Put\\(|@Patch\\(|@Delete\\(" apps/api/src/app/esrs -g '*controller.ts'
```

Find a controller by route segment:

```bash
rg -n "@Controller\\('.*request|@Controller\\('.*risk|@Controller\\('.*taxonomy" apps/api/src/app -g '*controller.ts'
```

Follow service calls:

```bash
rg -n "class .*Service|async .*\\(" apps/api/src/app/esrs/double-materiality
```

Find Mongoose schemas and persistence fields:

```bash
rg -n "@Schema|Prop\\(|SchemaFactory|mongoose|Model<" apps/api/src/app/esrs apps/api/src/app/reports
```

Find emitted/listened events:

```bash
rg -n "EventEmitter|emit\\(|@OnEvent|common/events" apps/api/src/app
```

Find queues and scheduled jobs:

```bash
rg -n "BullModule|@Processor|@Process|@Cron|ScheduleModule|Queue" apps/api/src/app
```

## Core Searches

List Core controllers:

```bash
rg -n "@Controller\\(" apps/core/src -g '*controller.ts'
```

Find global config endpoints:

```bash
rg -n "esrs-|vsme-|eu-taxonomy|risks|guidance|datapoint" apps/core/src/global apps/core/src/migrations-data
```

Find config/framework logic:

```bash
rg -n "latest|framework|configName|version" apps/core/src/config apps/core/src/framework libs/model/src/core libs/data-access/src/lib
```

Find API use of Core:

```bash
rg -n "CoreService|coreService|latest config|global config|CoreSync" apps/api/src/app libs/helpers/src libs/model/src
```

## Shared Contract Searches

Find a model type:

```bash
rg -n "interface .*Report|type .*Report|class .*Report" libs/model/src/esrs libs/model/src/decarbonisation-v2
```

Find helper constants:

```bash
rg -n "export const|export enum|Permission|ModuleNameShortName" libs/helpers/src/lib
```

Find report/workflow route mapping:

```bash
rg -n "workflow|report|module" libs/helpers/src/lib/module-workflow-path.ts libs/model/src/workflows
```

## Migration Searches

Search historical changes before finalizing behaviour:

```bash
rg -n "esrs|vsme|decarb|taxonomy|supplier|risk|request|reporting-structure" apps/api/src/migrations apps/core/src/migrations apps/core/src/migrations-data
```

Find field additions/removals:

```bash
rg -n "\\$set|\\$unset|updateMany|insertMany|deleteMany|createIndex|dropIndex" apps/api/src/migrations
```

## Useful Domain Search Terms

ESRS:

```bash
rg -n "doubleMateriality|double-materiality|iro|stakeholder|disclosure|datapoint|gapAnalysis|simplified" apps libs
```

CO2:

```bash
rg -n "decarbonisation|decarbonization|emissionFactor|emission-factor|scope|activity|unit" apps libs
```

EU Taxonomy:

```bash
rg -n "taxonomy|alignment|eligibility|financialInformation|minimumSafeguards|accountStandard|industryCode" apps libs
```

Supply Chain:

```bash
rg -n "supplier|risk|saq|selfAssessment|coc|codeOfConduct|incident|grievance|lksg|ownBusiness|own-bussiness" apps libs
```

VSME:

```bash
rg -n "vsme|sustainabilityProfile|basic-comprehensive|public-report|disclosure-reporting" apps libs
```

Reduction Planner:

```bash
rg -n "reductionPlan|reduction-plan|target|scenario|measure|carbonPrice|warning" apps libs
```

## Guardrails

- Do not treat frontend hard-coded text as source of truth when a translation key exists. Use `tools/lookup_translation.py` against the Tolgee export.
- Do not assume an endpoint is unused because one route does not call it. Search contexts, hooks, drawers, modals, and Excel helpers.
- Do not assume missing integrations are absent from the product. The user noted that external services such as mailing may live in separate repos.
- Check both `decarbonisation` and `decarbonization` spellings.
- Check both `own-bussiness` and `ownBusiness` spellings.
