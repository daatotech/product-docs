# Proposed Knowledge Base Structure

This proposal restructures the Freshdesk export into a product-behavior knowledge base for AI use and later codebase enrichment. The target structure is organized around how the product works, not around how help-center articles happened to grow over time.

## Design Principles

- Use `module -> flow -> feature` as the primary hierarchy.
- Keep cross-module platform capabilities outside individual modules.
- Treat release notes and regulatory/news content as reference material, not product behavior.
- Preserve Freshdesk articles as source evidence, but create new canonical pages for cleaned-up behavior descriptions.
- Keep legacy behavior visible, but label it explicitly as legacy instead of mixing it into current workflows.
- Make each feature page ready for codebase enrichment: expected behavior, permissions, data model, states, validation, imports/exports, notifications, edge cases, and known gaps.

## Target Top-Level Tree

```text
docs/
  00-platform/
  10-esrs/
  20-co2-footprint/
  30-eu-taxonomy/
  40-supply-chain-sustainability/
  50-vsme/
  60-reduction-planner/
  90-reference/
  99-source-freshdesk/
```

`99-source-freshdesk/` should contain the current raw export, mostly unchanged. The new `00-90` sections should become the canonical AI-facing wiki.

## 00 Platform

Cross-module capabilities used by several modules.

```text
00-platform/
  overview.md
  access-and-identity/
    login.md
    language-settings.md
    user-management.md
    roles-and-permissions.md
  organization-model/
    reporting-structure.md
    entities.md
    child-entities.md
    hierarchy-levels.md
    entity-categories.md
    entity-identifiers-and-logos.md
  data-requests/
    request-lifecycle.md
    creating-requests.md
    answering-requests.md
    reviewing-and-validating-answers.md
    collaboration.md
    reminder-emails.md
    expired-links-and-missing-requests.md
  imports-exports/
    import-patterns.md
    export-patterns.md
  notifications-and-email/
    reminder-settings.md
```

Freshdesk sources to map here:
- General settings and configuration
- General setup onboarding
- Cross-module request handling guides
- Any module article whose real subject is platform request/review behavior

## 10 ESRS

ESRS should be split into three product flows: double materiality, gap analysis, and reporting.

```text
10-esrs/
  overview.md
  roles-and-permissions.md
  regulatory-context/
    csrd-and-esrs.md
    reporting-scope.md
    simplified-esrs-draft.md
    xbrl-tagging.md
  double-materiality/
    flow-overview.md
    create-or-import-assessment.md
    copy-assessment.md
    stakeholder-management.md
    stakeholder-surveys.md
    sustainability-matters-scope.md
    iro-management.md
    iro-import.md
    impact-risk-opportunity-assessment.md
    materiality-results.md
    definitions.md
    consolidation-and-scope.md
    manual-materiality-overrides.md
    industry-iro-suggestions/
      overview.md
      agriculture-and-farming.md
      banking.md
      ...
  gap-analysis/
    flow-overview.md
    conduct-gap-analysis.md
  reporting/
    flow-overview.md
    create-report.md
    include-dma-and-gap-analysis.md
    copy-report-data.md
    migration-to-simplified-draft.md
    import-co2-data.md
    determine-scope.md
    omissions-and-phase-ins.md
    prepare-data-collection.md
    datapoint-definitions.md
    consolidation-circles.md
    collect-data.md
    aggregation.md
    automatic-calculations.md
    write-final-report.md
    datapoint-download.md
    consolidate-reports.md
  analytics/
    esrs-kpi-dashboard.md
```

Codebase exploration should prioritize:
- Report lifecycle and state model
- ESRS datapoint model and definitions
- DMA assessment objects: stakeholders, matters, IROs, scoring, thresholds
- Data request generation and assignment logic
- Aggregation/consolidation rules
- Copy/migration logic between report versions
- XBRL export/tagging implementation

## 20 CO2 Footprint

CO2 should distinguish the current workflow from legacy flow and use GHG Protocol scope logic as a feature area, not as the full module structure.

```text
20-co2-footprint/
  overview.md
  roles-and-permissions.md
  current-workflow/
    flow-overview.md
    create-report.md
    copy-report-data.md
    assign-scopes.md
    add-and-assign-activities.md
    import-activities-step-2.md
    collect-data.md
    import-activities-step-3.md
    review-data.md
  scopes/
    overview.md
    scope-1.md
    scope-2.md
    scope-2-market-vs-location-based.md
    scope-3-overview.md
    scope-3-1-purchased-goods-and-services.md
    scope-3-2-capital-goods.md
    ...
  emission-factors/
    overview.md
    climatiq-data-sources.md
    missing-emission-factor.md
  data-model/
    activities.md
    units.md
    categories.md
    dates.md
    aggregation.md
  analytics/
    dashboard.md
  legacy-workflow/
    overview.md
    create-report.md
    add-activities.md
    search-and-report-activities.md
    import-data.md
    dashboard.md
```

Codebase exploration should prioritize:
- Difference between current and legacy CO2 workflows
- Report/activity/scope data model
- Emission factor matching and Climatiq integration
- Import templates and validation
- Review/approval states
- Aggregation across organization structure
- Dashboard calculations

## 30 EU Taxonomy

EU Taxonomy is a sequential assessment and reporting flow.

```text
30-eu-taxonomy/
  overview.md
  roles-and-permissions.md
  flow-overview.md
  setup/
    accounting-standards.md
    financial-data.md
  eligibility/
    eligibility-assessment.md
    selecting-activities.md
    activity-names.md
  alignment/
    alignment-assessment.md
    minimum-safeguards.md
  data-collection/
    entity-data-collection.md
  analytics-and-export/
    analytics-and-reporting.md
```

Codebase exploration should prioritize:
- Activity taxonomy and eligibility mapping
- Alignment question/criteria model
- Minimum safeguards handling
- Financial KPI input and calculation rules
- Entity-level data collection
- Analytics/export outputs

## 40 Supply Chain Sustainability

This module should be organized around supplier lifecycle, risk assessment, actions, incidents, and reporting.

```text
40-supply-chain-sustainability/
  overview.md
  roles-and-permissions.md
  setup/
    risk-methodology.md
    supplier-code-of-conduct.md
    questionnaire-thresholds.md
  supplier-repository/
    repository-overview.md
    import-suppliers.md
    supplier-profile.md
    update-suppliers-through-import.md
    export-supplier-data.md
    supplier-login-troubleshooting.md
  supplier-requests/
    sending-requests.md
    supplier-facing-request-handling.md
  risk-assessment/
    flow-overview.md
    risk-assessment-logic.md
    abstract-risk-score.md
    concrete-risk-score.md
    risk-priority.md
    safe-supplier-status.md
  actions-and-measures/
    code-of-conduct-approval.md
    self-assessment-questionnaires.md
    preventative-measures.md
    remedial-actions.md
  incidents-and-grievances/
    grievance-mechanism.md
    add-incident.md
    incident-page.md
  reporting/
    bafa-report.md
```

Codebase exploration should prioritize:
- Supplier entity model and import/update matching
- Abstract and concrete risk calculation
- Risk methodology configuration
- Questionnaire and request workflows
- Measures/remediation lifecycle
- Incident and grievance models
- BAFA export generation

## 50 VSME

VSME has a similar reporting flow to ESRS, but should remain separate because the framework and report structure differ.

```text
50-vsme/
  overview.md
  roles-and-permissions.md
  sustainability-profile/
    profile-overview.md
  reporting/
    flow-overview.md
    create-report.md
    import-co2-data.md
    reuse-esrs-data.md
    basic-module.md
    comprehensive-module.md
    determine-scope.md
    prepare-data-collection.md
    datapoint-definitions.md
    consolidation-circles.md
    user-assignments.md
    collection-methods.md
    collect-data.md
    write-final-report.md
```

Codebase exploration should prioritize:
- VSME report schema
- Differences between Basic and Comprehensive modules
- Reuse logic from ESRS and CO2
- Data request and assignment behavior
- Report writing/export behavior

## 60 Reduction Planner

Reduction Planner should sit near CO2 conceptually, but as its own module because it has target/planning behavior beyond footprint measurement.

```text
60-reduction-planner/
  overview.md
  flow-overview.md
  baseline-and-forecast/
    business-as-usual-forecast.md
  targets/
    set-reduction-targets.md
    sbti-alignment.md
  planning/
    start-reduction-plan.md
    reduction-planning-and-sbti.md
    carbon-price.md
```

Codebase exploration should prioritize:
- Baseline source and CO2 report dependency
- BAU forecast calculation
- Target model and SBTi alignment checks
- Reduction plan entities/actions
- Carbon price assumptions and outputs

## 90 Reference

Reference content that should not drive the product-behavior tree.

```text
90-reference/
  onboarding/
    getting-started.md
    module-feature-lists.md
  release-notes/
    software-updates/
    regulatory-updates/
  sustainability-knowledge/
    simplified-esrs.md
    csrd-trilogue.md
    taxonomy-amendments.md
```

Freshdesk sources to map here:
- Product and regulatory updates
- Sustainability news articles
- Feature-list articles, unless they are decomposed into canonical feature pages
- High-level onboarding articles that duplicate module flow pages

## Canonical Page Template

Every future canonical feature page should use this shape:

```markdown
# Feature Name

## Purpose

## User Roles And Permissions

## Entry Points

## Main User Flow

## System Behavior

## Data Model

## States And Statuses

## Validation And Error Handling

## Imports, Exports, And Integrations

## Notifications

## Edge Cases

## Source Evidence

## Code References

## Open Questions
```

For flow overview pages, use:

```markdown
# Flow Name

## Goal

## Actors

## Preconditions

## Flow Steps

## Feature Pages

## Cross-Module Dependencies

## Code Exploration Checklist
```

## Migration Approach

1. Keep the current Freshdesk export as immutable source material under `99-source-freshdesk/`.
2. Create the canonical `docs/00-...` tree manually or with a mapping script.
3. Move article content only when it describes durable product behavior.
4. Split mixed articles into multiple canonical pages where one article covers several features.
5. Merge duplicate articles where Freshdesk has both onboarding and detailed feature pages.
6. Add `source_evidence` links from canonical pages back to the Freshdesk source article paths.
7. During codebase analysis, enrich canonical pages rather than editing the source export.

## Immediate Priorities For Codebase Exploration

Start with high-value, high-complexity flows:

1. ESRS reporting: report lifecycle, datapoints, assignments, aggregation, final report output.
2. ESRS double materiality: IRO model, stakeholders, scoring, materiality thresholds.
3. CO2 current workflow: report/activity/scope model, imports, emission factors, review.
4. Supply Chain risk assessment: supplier model, risk scoring, requests, measures.
5. Platform data requests: request creation, recipient experience, review, reminders.

These areas are both commercially important and under-described by the current help-center content.
