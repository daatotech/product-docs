#!/usr/bin/env python3
"""
Build the canonical Daato product-behavior wiki from the raw Freshdesk export.

The source export remains under docs/99-source-freshdesk. This script creates
the docs/00-90 canonical structure, copies relevant user-facing article bodies
into the new pages, and writes a source map for traceability.
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS_ROOT = ROOT / "docs"
SOURCE_ROOT = DOCS_ROOT / "99-source-freshdesk"
METADATA_PATH = SOURCE_ROOT / "metadata" / "freshdesk-articles.json"

CANONICAL_DIRS = [
    "00-platform",
    "10-esrs",
    "20-co2-footprint",
    "30-eu-taxonomy",
    "40-supply-chain-sustainability",
    "50-vsme",
    "60-reduction-planner",
    "90-reference",
]


@dataclasses.dataclass(frozen=True)
class SourceArticle:
    title: str
    source_url: str
    article_id: str
    category: str
    folder: str
    markdown_path: str


@dataclasses.dataclass
class Page:
    path: str
    title: str
    module: str
    flow: str
    purpose: str
    checklist: list[str]


def clean_slug(value: str) -> str:
    value = value.replace("&", " and ").replace("CO2", "co2").replace("CO₂", "co2")
    value = re.sub(r"[^A-Za-z0-9]+", "-", value)
    return re.sub(r"-+", "-", value).strip("-").lower() or "untitled"


def title_from_path(path: str) -> str:
    stem = Path(path).stem
    return " ".join(part.capitalize() for part in stem.split("-"))


def read_sources() -> list[SourceArticle]:
    data = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    return [
        SourceArticle(
            title=item["title"],
            source_url=item["source_url"],
            article_id=item["article_id"],
            category=item["category"],
            folder=item["folder"],
            markdown_path=item["markdown_path"],
        )
        for item in data["articles"]
    ]


def default_purpose(title: str) -> str:
    return (
        f"Canonical product-behavior page for {title}. It is seeded from public "
        "Freshdesk material and prepared for deeper codebase enrichment."
    )


def page(path: str, title: str, module: str, flow: str = "", purpose: str | None = None) -> Page:
    return Page(
        path=path,
        title=title,
        module=module,
        flow=flow,
        purpose=purpose or default_purpose(title),
        checklist=[
            "Identify frontend routes, screens, and permission gates.",
            "Identify backend models, services, jobs, and API endpoints.",
            "Document lifecycle states, validation rules, calculations, and side effects.",
            "Document imports, exports, notifications, integrations, and edge cases.",
        ],
    )


STATIC_PAGES: dict[str, Page] = {
    "docs/00-platform/overview.md": page("docs/00-platform/overview.md", "Platform Overview", "Platform"),
    "docs/00-platform/access-and-identity/login.md": page("docs/00-platform/access-and-identity/login.md", "Login", "Platform", "Access And Identity"),
    "docs/00-platform/access-and-identity/language-settings.md": page("docs/00-platform/access-and-identity/language-settings.md", "Language Settings", "Platform", "Access And Identity"),
    "docs/00-platform/access-and-identity/user-management.md": page("docs/00-platform/access-and-identity/user-management.md", "User Management", "Platform", "Access And Identity"),
    "docs/00-platform/access-and-identity/roles-and-permissions.md": page("docs/00-platform/access-and-identity/roles-and-permissions.md", "Roles And Permissions", "Platform", "Access And Identity"),
    "docs/00-platform/organization-model/reporting-structure.md": page("docs/00-platform/organization-model/reporting-structure.md", "Reporting Structure", "Platform", "Organization Model"),
    "docs/00-platform/organization-model/entities.md": page("docs/00-platform/organization-model/entities.md", "Entities", "Platform", "Organization Model"),
    "docs/00-platform/organization-model/units.md": page("docs/00-platform/organization-model/units.md", "Units", "Platform", "Organization Model"),
    "docs/00-platform/organization-model/hierarchy-levels.md": page("docs/00-platform/organization-model/hierarchy-levels.md", "Hierarchy Levels", "Platform", "Organization Model"),
    "docs/00-platform/organization-model/entity-categories.md": page("docs/00-platform/organization-model/entity-categories.md", "Entity Categories", "Platform", "Organization Model"),
    "docs/00-platform/organization-model/entity-identifiers-and-logos.md": page("docs/00-platform/organization-model/entity-identifiers-and-logos.md", "Entity Identifiers And Logos", "Platform", "Organization Model"),
    "docs/00-platform/data-requests/request-lifecycle.md": page("docs/00-platform/data-requests/request-lifecycle.md", "Data Request Lifecycle", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/creating-requests.md": page("docs/00-platform/data-requests/creating-requests.md", "Creating Data Requests", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/answering-requests.md": page("docs/00-platform/data-requests/answering-requests.md", "Answering Data Requests", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/reviewing-and-validating-answers.md": page("docs/00-platform/data-requests/reviewing-and-validating-answers.md", "Reviewing And Validating Answers", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/collaboration.md": page("docs/00-platform/data-requests/collaboration.md", "Collaboration", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/reminder-emails.md": page("docs/00-platform/data-requests/reminder-emails.md", "Reminder Emails", "Platform", "Data Requests"),
    "docs/00-platform/data-requests/expired-links-and-missing-requests.md": page("docs/00-platform/data-requests/expired-links-and-missing-requests.md", "Expired Links And Missing Requests", "Platform", "Data Requests"),
    "docs/00-platform/imports-exports/import-patterns.md": page("docs/00-platform/imports-exports/import-patterns.md", "Import Patterns", "Platform", "Imports And Exports"),
    "docs/00-platform/imports-exports/export-patterns.md": page("docs/00-platform/imports-exports/export-patterns.md", "Export Patterns", "Platform", "Imports And Exports"),
    "docs/00-platform/notifications-and-email/reminder-settings.md": page("docs/00-platform/notifications-and-email/reminder-settings.md", "Email Settings", "Platform", "Notifications And Email"),

    "docs/10-esrs/overview.md": page("docs/10-esrs/overview.md", "ESRS Overview", "ESRS"),
    "docs/10-esrs/roles-and-permissions.md": page("docs/10-esrs/roles-and-permissions.md", "ESRS Roles And Permissions", "ESRS"),
    "docs/10-esrs/regulatory-context/csrd-and-esrs.md": page("docs/10-esrs/regulatory-context/csrd-and-esrs.md", "CSRD And ESRS", "ESRS", "Regulatory Context"),
    "docs/10-esrs/regulatory-context/reporting-scope.md": page("docs/10-esrs/regulatory-context/reporting-scope.md", "Reporting Scope", "ESRS", "Regulatory Context"),
    "docs/10-esrs/regulatory-context/simplified-esrs-draft.md": page("docs/10-esrs/regulatory-context/simplified-esrs-draft.md", "Simplified ESRS Draft", "ESRS", "Regulatory Context"),
    "docs/10-esrs/regulatory-context/xbrl-tagging.md": page("docs/10-esrs/regulatory-context/xbrl-tagging.md", "XBRL Tagging", "ESRS", "Regulatory Context"),
    "docs/10-esrs/double-materiality/flow-overview.md": page("docs/10-esrs/double-materiality/flow-overview.md", "Double Materiality Flow Overview", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/create-or-import-assessment.md": page("docs/10-esrs/double-materiality/create-or-import-assessment.md", "Create Or Import Assessment", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/copy-assessment.md": page("docs/10-esrs/double-materiality/copy-assessment.md", "Copy Assessment", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/stakeholder-management.md": page("docs/10-esrs/double-materiality/stakeholder-management.md", "Stakeholder Management", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/stakeholder-surveys.md": page("docs/10-esrs/double-materiality/stakeholder-surveys.md", "Stakeholder Surveys", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/sustainability-matters-scope.md": page("docs/10-esrs/double-materiality/sustainability-matters-scope.md", "Sustainability Matters Scope", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/iro-management.md": page("docs/10-esrs/double-materiality/iro-management.md", "IRO Management", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/iro-import.md": page("docs/10-esrs/double-materiality/iro-import.md", "IRO Import", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/impact-risk-opportunity-assessment.md": page("docs/10-esrs/double-materiality/impact-risk-opportunity-assessment.md", "Impact Risk Opportunity Assessment", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/materiality-results.md": page("docs/10-esrs/double-materiality/materiality-results.md", "Materiality Results", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/definitions.md": page("docs/10-esrs/double-materiality/definitions.md", "Definitions", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/consolidation-and-scope.md": page("docs/10-esrs/double-materiality/consolidation-and-scope.md", "Consolidation And Scope", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/manual-materiality-overrides.md": page("docs/10-esrs/double-materiality/manual-materiality-overrides.md", "Manual Materiality Overrides", "ESRS", "Double Materiality"),
    "docs/10-esrs/double-materiality/industry-iro-suggestions/overview.md": page("docs/10-esrs/double-materiality/industry-iro-suggestions/overview.md", "Industry IRO Suggestions", "ESRS", "Double Materiality"),
    "docs/10-esrs/gap-analysis/flow-overview.md": page("docs/10-esrs/gap-analysis/flow-overview.md", "Gap Analysis Flow Overview", "ESRS", "Gap Analysis"),
    "docs/10-esrs/gap-analysis/conduct-gap-analysis.md": page("docs/10-esrs/gap-analysis/conduct-gap-analysis.md", "Conduct Gap Analysis", "ESRS", "Gap Analysis"),
    "docs/10-esrs/reporting/flow-overview.md": page("docs/10-esrs/reporting/flow-overview.md", "ESRS Reporting Flow Overview", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/request-handling.md": page("docs/10-esrs/reporting/request-handling.md", "ESRS Request Handling", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/create-report.md": page("docs/10-esrs/reporting/create-report.md", "Create ESRS Report", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/include-dma-and-gap-analysis.md": page("docs/10-esrs/reporting/include-dma-and-gap-analysis.md", "Include DMA And Gap Analysis", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/copy-report-data.md": page("docs/10-esrs/reporting/copy-report-data.md", "Copy Report Data", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/migration-to-simplified-draft.md": page("docs/10-esrs/reporting/migration-to-simplified-draft.md", "Migration To Simplified Draft", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/import-co2-data.md": page("docs/10-esrs/reporting/import-co2-data.md", "Import CO2 Data", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/determine-scope.md": page("docs/10-esrs/reporting/determine-scope.md", "Determine Scope", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/omissions-and-phase-ins.md": page("docs/10-esrs/reporting/omissions-and-phase-ins.md", "Omissions And Phase-Ins", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/prepare-data-collection.md": page("docs/10-esrs/reporting/prepare-data-collection.md", "Prepare Data Collection", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/datapoint-definitions.md": page("docs/10-esrs/reporting/datapoint-definitions.md", "Datapoint Definitions", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/consolidation-circles.md": page("docs/10-esrs/reporting/consolidation-circles.md", "Consolidation Circles", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/collect-data.md": page("docs/10-esrs/reporting/collect-data.md", "Collect Data", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/aggregation.md": page("docs/10-esrs/reporting/aggregation.md", "Aggregation", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/automatic-calculations.md": page("docs/10-esrs/reporting/automatic-calculations.md", "Automatic Calculations", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/write-final-report.md": page("docs/10-esrs/reporting/write-final-report.md", "Write Final Report", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/mapping-sustainability-topics-to-datapoints.md": page("docs/10-esrs/reporting/mapping-sustainability-topics-to-datapoints.md", "Mapping Sustainability Topics To Datapoints", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/datapoint-download.md": page("docs/10-esrs/reporting/datapoint-download.md", "Datapoint Download", "ESRS", "Reporting"),
    "docs/10-esrs/reporting/consolidate-reports.md": page("docs/10-esrs/reporting/consolidate-reports.md", "Consolidate Reports", "ESRS", "Reporting"),
    "docs/10-esrs/analytics/esrs-kpi-dashboard.md": page("docs/10-esrs/analytics/esrs-kpi-dashboard.md", "ESRS KPI Dashboard", "ESRS", "Analytics"),

    "docs/20-co2-footprint/overview.md": page("docs/20-co2-footprint/overview.md", "CO2 Footprint Overview", "CO2 Footprint"),
    "docs/20-co2-footprint/roles-and-permissions.md": page("docs/20-co2-footprint/roles-and-permissions.md", "CO2 Roles And Permissions", "CO2 Footprint"),
    "docs/20-co2-footprint/current-workflow/flow-overview.md": page("docs/20-co2-footprint/current-workflow/flow-overview.md", "CO2 Current Workflow Overview", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/create-report.md": page("docs/20-co2-footprint/current-workflow/create-report.md", "Create CO2 Report", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/copy-report-data.md": page("docs/20-co2-footprint/current-workflow/copy-report-data.md", "Copy CO2 Report Data", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/assign-scopes.md": page("docs/20-co2-footprint/current-workflow/assign-scopes.md", "Assign Scopes", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/add-and-assign-activities.md": page("docs/20-co2-footprint/current-workflow/add-and-assign-activities.md", "Add And Assign Activities", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/import-activities-step-2.md": page("docs/20-co2-footprint/current-workflow/import-activities-step-2.md", "Import Activities Step 2", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/collect-data.md": page("docs/20-co2-footprint/current-workflow/collect-data.md", "Collect CO2 Data", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/import-activities-step-3.md": page("docs/20-co2-footprint/current-workflow/import-activities-step-3.md", "Import Activities Step 3", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/current-workflow/review-data.md": page("docs/20-co2-footprint/current-workflow/review-data.md", "Review CO2 Data", "CO2 Footprint", "Current Workflow"),
    "docs/20-co2-footprint/scopes/overview.md": page("docs/20-co2-footprint/scopes/overview.md", "Scopes Overview", "CO2 Footprint", "Scopes"),
    "docs/20-co2-footprint/scopes/scope-1.md": page("docs/20-co2-footprint/scopes/scope-1.md", "Scope 1", "CO2 Footprint", "Scopes"),
    "docs/20-co2-footprint/scopes/scope-2.md": page("docs/20-co2-footprint/scopes/scope-2.md", "Scope 2", "CO2 Footprint", "Scopes"),
    "docs/20-co2-footprint/scopes/scope-2-market-vs-location-based.md": page("docs/20-co2-footprint/scopes/scope-2-market-vs-location-based.md", "Scope 2 Market Vs Location Based", "CO2 Footprint", "Scopes"),
    "docs/20-co2-footprint/scopes/scope-3-overview.md": page("docs/20-co2-footprint/scopes/scope-3-overview.md", "Scope 3 Overview", "CO2 Footprint", "Scopes"),
    "docs/20-co2-footprint/emission-factors/overview.md": page("docs/20-co2-footprint/emission-factors/overview.md", "Emission Factors Overview", "CO2 Footprint", "Emission Factors"),
    "docs/20-co2-footprint/emission-factors/climatiq-data-sources.md": page("docs/20-co2-footprint/emission-factors/climatiq-data-sources.md", "Climatiq Data Sources", "CO2 Footprint", "Emission Factors"),
    "docs/20-co2-footprint/emission-factors/missing-emission-factor.md": page("docs/20-co2-footprint/emission-factors/missing-emission-factor.md", "Missing Emission Factor", "CO2 Footprint", "Emission Factors"),
    "docs/20-co2-footprint/data-model/activities.md": page("docs/20-co2-footprint/data-model/activities.md", "Activities", "CO2 Footprint", "Data Model"),
    "docs/20-co2-footprint/data-model/units.md": page("docs/20-co2-footprint/data-model/units.md", "Units", "CO2 Footprint", "Data Model"),
    "docs/20-co2-footprint/data-model/categories.md": page("docs/20-co2-footprint/data-model/categories.md", "Categories", "CO2 Footprint", "Data Model"),
    "docs/20-co2-footprint/data-model/dates.md": page("docs/20-co2-footprint/data-model/dates.md", "Dates", "CO2 Footprint", "Data Model"),
    "docs/20-co2-footprint/data-model/aggregation.md": page("docs/20-co2-footprint/data-model/aggregation.md", "Aggregation", "CO2 Footprint", "Data Model"),
    "docs/20-co2-footprint/analytics/dashboard.md": page("docs/20-co2-footprint/analytics/dashboard.md", "CO2 Dashboard", "CO2 Footprint", "Analytics"),
    "docs/20-co2-footprint/legacy-workflow/overview.md": page("docs/20-co2-footprint/legacy-workflow/overview.md", "Legacy CO2 Workflow Overview", "CO2 Footprint", "Legacy Workflow"),
    "docs/20-co2-footprint/legacy-workflow/create-report.md": page("docs/20-co2-footprint/legacy-workflow/create-report.md", "Legacy Create Report", "CO2 Footprint", "Legacy Workflow"),
    "docs/20-co2-footprint/legacy-workflow/add-activities.md": page("docs/20-co2-footprint/legacy-workflow/add-activities.md", "Legacy Add Activities", "CO2 Footprint", "Legacy Workflow"),
    "docs/20-co2-footprint/legacy-workflow/search-and-report-activities.md": page("docs/20-co2-footprint/legacy-workflow/search-and-report-activities.md", "Legacy Search And Report Activities", "CO2 Footprint", "Legacy Workflow"),
    "docs/20-co2-footprint/legacy-workflow/import-data.md": page("docs/20-co2-footprint/legacy-workflow/import-data.md", "Legacy Import Data", "CO2 Footprint", "Legacy Workflow"),
    "docs/20-co2-footprint/legacy-workflow/dashboard.md": page("docs/20-co2-footprint/legacy-workflow/dashboard.md", "Legacy Dashboard", "CO2 Footprint", "Legacy Workflow"),

    "docs/30-eu-taxonomy/overview.md": page("docs/30-eu-taxonomy/overview.md", "EU Taxonomy Overview", "EU Taxonomy"),
    "docs/30-eu-taxonomy/roles-and-permissions.md": page("docs/30-eu-taxonomy/roles-and-permissions.md", "EU Taxonomy Roles And Permissions", "EU Taxonomy"),
    "docs/30-eu-taxonomy/flow-overview.md": page("docs/30-eu-taxonomy/flow-overview.md", "EU Taxonomy Flow Overview", "EU Taxonomy"),
    "docs/30-eu-taxonomy/setup/accounting-standards.md": page("docs/30-eu-taxonomy/setup/accounting-standards.md", "Accounting Standards", "EU Taxonomy", "Setup"),
    "docs/30-eu-taxonomy/setup/financial-data.md": page("docs/30-eu-taxonomy/setup/financial-data.md", "Financial Data", "EU Taxonomy", "Setup"),
    "docs/30-eu-taxonomy/eligibility/eligibility-assessment.md": page("docs/30-eu-taxonomy/eligibility/eligibility-assessment.md", "Eligibility Assessment", "EU Taxonomy", "Eligibility"),
    "docs/30-eu-taxonomy/eligibility/selecting-activities.md": page("docs/30-eu-taxonomy/eligibility/selecting-activities.md", "Selecting Activities", "EU Taxonomy", "Eligibility"),
    "docs/30-eu-taxonomy/eligibility/activity-names.md": page("docs/30-eu-taxonomy/eligibility/activity-names.md", "Activity Names", "EU Taxonomy", "Eligibility"),
    "docs/30-eu-taxonomy/alignment/alignment-assessment.md": page("docs/30-eu-taxonomy/alignment/alignment-assessment.md", "Alignment Assessment", "EU Taxonomy", "Alignment"),
    "docs/30-eu-taxonomy/alignment/minimum-safeguards.md": page("docs/30-eu-taxonomy/alignment/minimum-safeguards.md", "Minimum Safeguards", "EU Taxonomy", "Alignment"),
    "docs/30-eu-taxonomy/data-collection/entity-data-collection.md": page("docs/30-eu-taxonomy/data-collection/entity-data-collection.md", "Entity Data Collection", "EU Taxonomy", "Data Collection"),
    "docs/30-eu-taxonomy/analytics-and-export/analytics-and-reporting.md": page("docs/30-eu-taxonomy/analytics-and-export/analytics-and-reporting.md", "Analytics And Reporting", "EU Taxonomy", "Analytics And Export"),

    "docs/40-supply-chain-sustainability/overview.md": page("docs/40-supply-chain-sustainability/overview.md", "Supply Chain Sustainability Overview", "Supply Chain Sustainability"),
    "docs/40-supply-chain-sustainability/roles-and-permissions.md": page("docs/40-supply-chain-sustainability/roles-and-permissions.md", "Supply Chain Roles And Permissions", "Supply Chain Sustainability"),
    "docs/40-supply-chain-sustainability/setup/risk-methodology.md": page("docs/40-supply-chain-sustainability/setup/risk-methodology.md", "Risk Methodology", "Supply Chain Sustainability", "Setup"),
    "docs/40-supply-chain-sustainability/setup/supplier-code-of-conduct.md": page("docs/40-supply-chain-sustainability/setup/supplier-code-of-conduct.md", "Supplier Code Of Conduct", "Supply Chain Sustainability", "Setup"),
    "docs/40-supply-chain-sustainability/setup/questionnaire-thresholds.md": page("docs/40-supply-chain-sustainability/setup/questionnaire-thresholds.md", "Questionnaire Thresholds", "Supply Chain Sustainability", "Setup"),
    "docs/40-supply-chain-sustainability/supplier-repository/repository-overview.md": page("docs/40-supply-chain-sustainability/supplier-repository/repository-overview.md", "Supplier Repository Overview", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-repository/import-suppliers.md": page("docs/40-supply-chain-sustainability/supplier-repository/import-suppliers.md", "Import Suppliers", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-repository/supplier-profile.md": page("docs/40-supply-chain-sustainability/supplier-repository/supplier-profile.md", "Supplier Profile", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-repository/update-suppliers-through-import.md": page("docs/40-supply-chain-sustainability/supplier-repository/update-suppliers-through-import.md", "Update Suppliers Through Import", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-repository/export-supplier-data.md": page("docs/40-supply-chain-sustainability/supplier-repository/export-supplier-data.md", "Export Supplier Data", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-repository/supplier-login-troubleshooting.md": page("docs/40-supply-chain-sustainability/supplier-repository/supplier-login-troubleshooting.md", "Supplier Login Troubleshooting", "Supply Chain Sustainability", "Supplier Repository"),
    "docs/40-supply-chain-sustainability/supplier-requests/sending-requests.md": page("docs/40-supply-chain-sustainability/supplier-requests/sending-requests.md", "Sending Supplier Requests", "Supply Chain Sustainability", "Supplier Requests"),
    "docs/40-supply-chain-sustainability/supplier-requests/supplier-facing-request-handling.md": page("docs/40-supply-chain-sustainability/supplier-requests/supplier-facing-request-handling.md", "Supplier-Facing Request Handling", "Supply Chain Sustainability", "Supplier Requests"),
    "docs/40-supply-chain-sustainability/supplier-requests/request-handling.md": page("docs/40-supply-chain-sustainability/supplier-requests/request-handling.md", "Supply Chain Request Handling", "Supply Chain Sustainability", "Supplier Requests"),
    "docs/40-supply-chain-sustainability/risk-assessment/flow-overview.md": page("docs/40-supply-chain-sustainability/risk-assessment/flow-overview.md", "Risk Assessment Flow Overview", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/risk-assessment/risk-assessment-logic.md": page("docs/40-supply-chain-sustainability/risk-assessment/risk-assessment-logic.md", "Risk Assessment Logic", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/risk-assessment/abstract-risk-score.md": page("docs/40-supply-chain-sustainability/risk-assessment/abstract-risk-score.md", "Abstract Risk Score", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/risk-assessment/concrete-risk-score.md": page("docs/40-supply-chain-sustainability/risk-assessment/concrete-risk-score.md", "Concrete Risk Score", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/risk-assessment/risk-priority.md": page("docs/40-supply-chain-sustainability/risk-assessment/risk-priority.md", "Risk Priority", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/risk-assessment/safe-supplier-status.md": page("docs/40-supply-chain-sustainability/risk-assessment/safe-supplier-status.md", "Safe Supplier Status", "Supply Chain Sustainability", "Risk Assessment"),
    "docs/40-supply-chain-sustainability/actions-and-measures/code-of-conduct-approval.md": page("docs/40-supply-chain-sustainability/actions-and-measures/code-of-conduct-approval.md", "Code Of Conduct Approval", "Supply Chain Sustainability", "Actions And Measures"),
    "docs/40-supply-chain-sustainability/actions-and-measures/self-assessment-questionnaires.md": page("docs/40-supply-chain-sustainability/actions-and-measures/self-assessment-questionnaires.md", "Self-Assessment Questionnaires", "Supply Chain Sustainability", "Actions And Measures"),
    "docs/40-supply-chain-sustainability/actions-and-measures/preventative-measures.md": page("docs/40-supply-chain-sustainability/actions-and-measures/preventative-measures.md", "Preventative Measures", "Supply Chain Sustainability", "Actions And Measures"),
    "docs/40-supply-chain-sustainability/actions-and-measures/remedial-actions.md": page("docs/40-supply-chain-sustainability/actions-and-measures/remedial-actions.md", "Remedial Actions", "Supply Chain Sustainability", "Actions And Measures"),
    "docs/40-supply-chain-sustainability/incidents-and-grievances/grievance-mechanism.md": page("docs/40-supply-chain-sustainability/incidents-and-grievances/grievance-mechanism.md", "Grievance Mechanism", "Supply Chain Sustainability", "Incidents And Grievances"),
    "docs/40-supply-chain-sustainability/incidents-and-grievances/add-incident.md": page("docs/40-supply-chain-sustainability/incidents-and-grievances/add-incident.md", "Add Incident", "Supply Chain Sustainability", "Incidents And Grievances"),
    "docs/40-supply-chain-sustainability/incidents-and-grievances/incident-page.md": page("docs/40-supply-chain-sustainability/incidents-and-grievances/incident-page.md", "Incident Page", "Supply Chain Sustainability", "Incidents And Grievances"),
    "docs/40-supply-chain-sustainability/reporting/bafa-report.md": page("docs/40-supply-chain-sustainability/reporting/bafa-report.md", "BAFA Report", "Supply Chain Sustainability", "Reporting"),

    "docs/50-vsme/overview.md": page("docs/50-vsme/overview.md", "VSME Overview", "VSME"),
    "docs/50-vsme/roles-and-permissions.md": page("docs/50-vsme/roles-and-permissions.md", "VSME Roles And Permissions", "VSME"),
    "docs/50-vsme/sustainability-profile/profile-overview.md": page("docs/50-vsme/sustainability-profile/profile-overview.md", "Sustainability Profile", "VSME", "Sustainability Profile"),
    "docs/50-vsme/reporting/flow-overview.md": page("docs/50-vsme/reporting/flow-overview.md", "VSME Reporting Flow Overview", "VSME", "Reporting"),
    "docs/50-vsme/reporting/create-report.md": page("docs/50-vsme/reporting/create-report.md", "Create VSME Report", "VSME", "Reporting"),
    "docs/50-vsme/reporting/import-co2-data.md": page("docs/50-vsme/reporting/import-co2-data.md", "Import CO2 Data", "VSME", "Reporting"),
    "docs/50-vsme/reporting/reuse-esrs-data.md": page("docs/50-vsme/reporting/reuse-esrs-data.md", "Reuse ESRS Data", "VSME", "Reporting"),
    "docs/50-vsme/reporting/basic-module.md": page("docs/50-vsme/reporting/basic-module.md", "Basic Module", "VSME", "Reporting"),
    "docs/50-vsme/reporting/comprehensive-module.md": page("docs/50-vsme/reporting/comprehensive-module.md", "Comprehensive Module", "VSME", "Reporting"),
    "docs/50-vsme/reporting/determine-scope.md": page("docs/50-vsme/reporting/determine-scope.md", "Determine Scope", "VSME", "Reporting"),
    "docs/50-vsme/reporting/prepare-data-collection.md": page("docs/50-vsme/reporting/prepare-data-collection.md", "Prepare Data Collection", "VSME", "Reporting"),
    "docs/50-vsme/reporting/datapoint-definitions.md": page("docs/50-vsme/reporting/datapoint-definitions.md", "Datapoint Definitions", "VSME", "Reporting"),
    "docs/50-vsme/reporting/consolidation-circles.md": page("docs/50-vsme/reporting/consolidation-circles.md", "Consolidation Circles", "VSME", "Reporting"),
    "docs/50-vsme/reporting/user-assignments.md": page("docs/50-vsme/reporting/user-assignments.md", "User Assignments", "VSME", "Reporting"),
    "docs/50-vsme/reporting/collection-methods.md": page("docs/50-vsme/reporting/collection-methods.md", "Collection Methods", "VSME", "Reporting"),
    "docs/50-vsme/reporting/collect-data.md": page("docs/50-vsme/reporting/collect-data.md", "Collect Data", "VSME", "Reporting"),
    "docs/50-vsme/reporting/write-final-report.md": page("docs/50-vsme/reporting/write-final-report.md", "Write Final Report", "VSME", "Reporting"),

    "docs/60-reduction-planner/overview.md": page("docs/60-reduction-planner/overview.md", "Reduction Planner Overview", "Reduction Planner"),
    "docs/60-reduction-planner/flow-overview.md": page("docs/60-reduction-planner/flow-overview.md", "Reduction Planner Flow Overview", "Reduction Planner"),
    "docs/60-reduction-planner/baseline-and-forecast/business-as-usual-forecast.md": page("docs/60-reduction-planner/baseline-and-forecast/business-as-usual-forecast.md", "Business As Usual Forecast", "Reduction Planner", "Baseline And Forecast"),
    "docs/60-reduction-planner/targets/set-reduction-targets.md": page("docs/60-reduction-planner/targets/set-reduction-targets.md", "Set Reduction Targets", "Reduction Planner", "Targets"),
    "docs/60-reduction-planner/targets/sbti-alignment.md": page("docs/60-reduction-planner/targets/sbti-alignment.md", "SBTi Alignment", "Reduction Planner", "Targets"),
    "docs/60-reduction-planner/planning/start-reduction-plan.md": page("docs/60-reduction-planner/planning/start-reduction-plan.md", "Start Reduction Plan", "Reduction Planner", "Planning"),
    "docs/60-reduction-planner/planning/reduction-planning-and-sbti.md": page("docs/60-reduction-planner/planning/reduction-planning-and-sbti.md", "Reduction Planning And SBTi", "Reduction Planner", "Planning"),
    "docs/60-reduction-planner/planning/carbon-price.md": page("docs/60-reduction-planner/planning/carbon-price.md", "Carbon Price", "Reduction Planner", "Planning"),

    "docs/90-reference/onboarding/getting-started.md": page("docs/90-reference/onboarding/getting-started.md", "Getting Started", "Reference", "Onboarding"),
    "docs/90-reference/onboarding/module-feature-lists.md": page("docs/90-reference/onboarding/module-feature-lists.md", "Module Feature Lists", "Reference", "Onboarding"),
    "docs/90-reference/release-notes/software-updates/index.md": page("docs/90-reference/release-notes/software-updates/index.md", "Software Updates", "Reference", "Release Notes"),
    "docs/90-reference/release-notes/regulatory-updates/index.md": page("docs/90-reference/release-notes/regulatory-updates/index.md", "Regulatory Updates", "Reference", "Release Notes"),
    "docs/90-reference/sustainability-knowledge/index.md": page("docs/90-reference/sustainability-knowledge/index.md", "Sustainability Knowledge", "Reference", "Sustainability Knowledge"),
}


def target_for_source(source: SourceArticle) -> str:
    title = source.title
    folder = source.folder
    category = source.category

    if category == "Product & Regulatory updates":
        if folder == "Software Updates":
            return f"docs/90-reference/release-notes/software-updates/{clean_slug(title)}.md"
        if folder == "Regulatory Updates":
            return f"docs/90-reference/release-notes/regulatory-updates/{clean_slug(title)}.md"
        return f"docs/90-reference/sustainability-knowledge/{clean_slug(title)}.md"

    if category == "How to get started":
        if "FEATURE LIST" in title:
            return "docs/90-reference/onboarding/module-feature-lists.md"
        if title == "How to get started with Daato":
            return "docs/90-reference/onboarding/getting-started.md"
        if "DMA" in title:
            return "docs/10-esrs/double-materiality/flow-overview.md"
        if "ESRS reporting" in title or title == "Export Step 1 Selections":
            return "docs/10-esrs/reporting/flow-overview.md"
        if "EU Taxonomy" in title:
            return "docs/30-eu-taxonomy/flow-overview.md"
        if "CO2" in title or "CO₂" in title:
            return "docs/20-co2-footprint/current-workflow/flow-overview.md"
        if "Supply Chain" in title:
            return "docs/40-supply-chain-sustainability/overview.md"
        if "VSME" in title:
            return "docs/50-vsme/reporting/flow-overview.md"

    if category == "General settings and configuation":
        general = {
            "How to change your language settings?": "docs/00-platform/access-and-identity/language-settings.md",
            "This is how you or other users can log into Daato": "docs/00-platform/access-and-identity/login.md",
            "Access and understand the user management panel & the roles": "docs/00-platform/access-and-identity/user-management.md",
            "Add, remove or change roles of users": "docs/00-platform/access-and-identity/user-management.md",
            "How to request data?": "docs/00-platform/data-requests/creating-requests.md",
            "How to answer a data request you just received?": "docs/00-platform/data-requests/answering-requests.md",
            "How to review data request answers from a data provider?": "docs/00-platform/data-requests/reviewing-and-validating-answers.md",
            "Best Practices for Requesting Data Through the Daato System": "docs/00-platform/data-requests/creating-requests.md",
            "Request can't be found or activation link expired?": "docs/00-platform/data-requests/expired-links-and-missing-requests.md",
            "The collaboration feature": "docs/00-platform/data-requests/collaboration.md",
            "Email Settings: Reminders and how often they are sent": "docs/00-platform/data-requests/reminder-emails.md",
            "Understand the reporting structure tab": "docs/00-platform/organization-model/reporting-structure.md",
            "Add a entity to your reporting structure": "docs/00-platform/organization-model/entities.md",
            "Add a unit to your Reporting Structure": "docs/00-platform/organization-model/units.md",
            "Categories in the reporting structure": "docs/00-platform/organization-model/entity-categories.md",
            "Add more levels to the reporting structure": "docs/00-platform/organization-model/hierarchy-levels.md",
            "Upload your entity logo": "docs/00-platform/organization-model/entity-identifiers-and-logos.md",
            "Assign an ID to your entity": "docs/00-platform/organization-model/entity-identifiers-and-logos.md",
        }
        return general.get(title, "docs/00-platform/overview.md")

    if category == "ESRS":
        if folder == "DMA Double Materiality - IRO-Suggestions":
            return f"docs/10-esrs/double-materiality/industry-iro-suggestions/{clean_slug(title)}.md"
        esrs = {
            "The CSRD and the ESRS standards - what, who, when?": "docs/10-esrs/regulatory-context/csrd-and-esrs.md",
            "Consolidated or individual reporting - how to set it up?": "docs/10-esrs/regulatory-context/reporting-scope.md",
            "ESRS Module – Roles & Permissions Guide": "docs/10-esrs/roles-and-permissions.md",
            "XBRL-Tagging of CSRD Reports": "docs/10-esrs/regulatory-context/xbrl-tagging.md",
            "The Double Materiality Process on Daato": "docs/10-esrs/double-materiality/flow-overview.md",
            "Double Materiality Assessment under the ESRS Simplified Draft": "docs/10-esrs/double-materiality/flow-overview.md",
            "Start or import your Double Materiality Assessment!": "docs/10-esrs/double-materiality/create-or-import-assessment.md",
            "Copying a Double Materiality Assessment Report": "docs/10-esrs/double-materiality/copy-assessment.md",
            "Add and manage stakeholders": "docs/10-esrs/double-materiality/stakeholder-management.md",
            "How to involve stakeholders in the Double Materiality Assessment": "docs/10-esrs/double-materiality/stakeholder-surveys.md",
            "Which stakeholders to involve in your double materiality assessment?": "docs/10-esrs/double-materiality/stakeholder-management.md",
            "Select your relevant sustainability matters to define your DMA Scope": "docs/10-esrs/double-materiality/sustainability-matters-scope.md",
            "Add the impacts, risks and opportunities relevant for each material topic": "docs/10-esrs/double-materiality/iro-management.md",
            "Upload IROs into the DM process": "docs/10-esrs/double-materiality/iro-import.md",
            "Assess each impact, risk and opportunity": "docs/10-esrs/double-materiality/impact-risk-opportunity-assessment.md",
            "Step-by-Step: How to Create an Impact and Evaluate it's Materiality": "docs/10-esrs/double-materiality/impact-risk-opportunity-assessment.md",
            "Understand your Double Materiality Assessment results": "docs/10-esrs/double-materiality/materiality-results.md",
            "Set common definitions for key terms": "docs/10-esrs/double-materiality/definitions.md",
            "Consolidation / Determination of the scope of the assessment": "docs/10-esrs/double-materiality/consolidation-and-scope.md",
            "Change materiality levels of IROs or Sustainability Matters": "docs/10-esrs/double-materiality/manual-materiality-overrides.md",
            "Conduct your gap analysis": "docs/10-esrs/gap-analysis/conduct-gap-analysis.md",
            "Create a new ESRS report": "docs/10-esrs/reporting/create-report.md",
            "Include Your Double Materiality Assessment and Gap Analysis": "docs/10-esrs/reporting/include-dma-and-gap-analysis.md",
            "Copy data from an existing ESRS report": "docs/10-esrs/reporting/copy-report-data.md",
            "Copy data from an existing ESRS Delegated Act 2023 report to the ESRS Simplified Draft": "docs/10-esrs/reporting/migration-to-simplified-draft.md",
            "Importing CO2 Data into an ESRS Report": "docs/10-esrs/reporting/import-co2-data.md",
            "ESRS report, step 1: determine the scope": "docs/10-esrs/reporting/determine-scope.md",
            "ESRS report, step 1 (1): omission of data & phase-in provisions": "docs/10-esrs/reporting/omissions-and-phase-ins.md",
            "ESRS report, step 2: prepare the data collection": "docs/10-esrs/reporting/prepare-data-collection.md",
            "ESRS report, step 2 (1): Data point definitions": "docs/10-esrs/reporting/datapoint-definitions.md",
            "ESRS report, step 2 (2): Different consolidation circles": "docs/10-esrs/reporting/consolidation-circles.md",
            "ESRS report, step 3: collect data for all data points": "docs/10-esrs/reporting/collect-data.md",
            "ESRS report, step 3 (1): Understanding Aggregation": "docs/10-esrs/reporting/aggregation.md",
            "ESRS report, step 3 (1): Understanding Automatically Calculated Datapoints in Aggregations": "docs/10-esrs/reporting/automatic-calculations.md",
            "ESRS report, step 4: writing the final report": "docs/10-esrs/reporting/write-final-report.md",
            "Mapping of Sustainability Topics to ESRS Data Points": "docs/10-esrs/reporting/mapping-sustainability-topics-to-datapoints.md",
            "Download datapoints": "docs/10-esrs/reporting/datapoint-download.md",
            "Consolidating ESRS Reports": "docs/10-esrs/reporting/consolidate-reports.md",
            "How to analyse your sustainability performance along key ESRS KPIs": "docs/10-esrs/analytics/esrs-kpi-dashboard.md",
            "Guide to Handling Requests in EQS Sustainability Cockpit – ESRS Module": "docs/10-esrs/reporting/request-handling.md",
        }
        return esrs.get(title, "docs/10-esrs/overview.md")

    if category == "CO2 Footprint":
        if title.startswith("Scope 1"):
            return "docs/20-co2-footprint/scopes/scope-1.md"
        if title.startswith("Scope 2 -"):
            return "docs/20-co2-footprint/scopes/scope-2.md"
        if "Market-" in title or "Location-Based" in title:
            return "docs/20-co2-footprint/scopes/scope-2-market-vs-location-based.md"
        if title.startswith("Scope 3."):
            match = re.search(r"Scope 3\.(\d+)", title)
            suffix = match.group(1) if match else clean_slug(title)
            return f"docs/20-co2-footprint/scopes/scope-3-{suffix}.md"
        co2 = {
            "CO₂ Footprinting Module – Roles & Permissions Guide": "docs/20-co2-footprint/roles-and-permissions.md",
            "Create a new CO2 report": "docs/20-co2-footprint/current-workflow/create-report.md",
            "Copy data from an existing CO2 report": "docs/20-co2-footprint/current-workflow/copy-report-data.md",
            "How to collect data (in the new CO2 workflow)": "docs/20-co2-footprint/current-workflow/collect-data.md",
            "How to review data (in the new CO2 workflow)": "docs/20-co2-footprint/current-workflow/review-data.md",
            "How to add and assign activities (in the new CO2 workflow)": "docs/20-co2-footprint/current-workflow/add-and-assign-activities.md",
            "Importing activities through template in Step 2": "docs/20-co2-footprint/current-workflow/import-activities-step-2.md",
            "Importing activities through template in Step 3": "docs/20-co2-footprint/current-workflow/import-activities-step-3.md",
            "How to assign scopes (in the new CO2 workflow)": "docs/20-co2-footprint/current-workflow/assign-scopes.md",
            "How to specify the scope": "docs/20-co2-footprint/scopes/overview.md",
            "Scope 3 Reporting: Process, Challenges, and Strategic Importance": "docs/20-co2-footprint/scopes/scope-3-overview.md",
            "Climatiq Data Sources in the CO₂-Footprinting Module": "docs/20-co2-footprint/emission-factors/climatiq-data-sources.md",
            "Didn't find the right emission factor?": "docs/20-co2-footprint/emission-factors/missing-emission-factor.md",
            "Start your newly created report": "docs/20-co2-footprint/legacy-workflow/create-report.md",
            "How is the data aggregated across the organisation": "docs/20-co2-footprint/data-model/aggregation.md",
            "Importing Your Data to Daato: A Simple Guide": "docs/20-co2-footprint/legacy-workflow/import-data.md",
            "Working With Units in the CO₂-Footprinting Module": "docs/20-co2-footprint/data-model/units.md",
            "How to add activities": "docs/20-co2-footprint/legacy-workflow/add-activities.md",
            "How to search and report on the right activities": "docs/20-co2-footprint/legacy-workflow/search-and-report-activities.md",
            "Use individual categories": "docs/20-co2-footprint/data-model/categories.md",
            "Specify the date": "docs/20-co2-footprint/data-model/dates.md",
            "Analyse data on the dashboard": "docs/20-co2-footprint/analytics/dashboard.md",
        }
        return co2.get(title, "docs/20-co2-footprint/overview.md")

    if category == "EU Taxonomy":
        eu = {
            "Data collection from entities": "docs/30-eu-taxonomy/data-collection/entity-data-collection.md",
            "EU Taxonomy Module – Roles & Permissions Guide": "docs/30-eu-taxonomy/roles-and-permissions.md",
            "Eligibility assessment": "docs/30-eu-taxonomy/eligibility/eligibility-assessment.md",
            "Individual name for the activity": "docs/30-eu-taxonomy/eligibility/activity-names.md",
            "Selecting the right activities": "docs/30-eu-taxonomy/eligibility/selecting-activities.md",
            "Minimum safeguards - what they are and how to handle them?": "docs/30-eu-taxonomy/alignment/minimum-safeguards.md",
            "Alignment assessment": "docs/30-eu-taxonomy/alignment/alignment-assessment.md",
            "Adding financial data": "docs/30-eu-taxonomy/setup/financial-data.md",
            "Accounting standards": "docs/30-eu-taxonomy/setup/accounting-standards.md",
            "Analytics & Reporting - how to analyze the results and export them": "docs/30-eu-taxonomy/analytics-and-export/analytics-and-reporting.md",
        }
        return eu.get(title, "docs/30-eu-taxonomy/overview.md")

    if category == "Supply chain risk":
        supply = {
            "How to define custom risk assessment methodology": "docs/40-supply-chain-sustainability/setup/risk-methodology.md",
            "Upload your supplier code of conduct": "docs/40-supply-chain-sustainability/setup/supplier-code-of-conduct.md",
            "Threshold for self-assessment questionnaires": "docs/40-supply-chain-sustainability/setup/questionnaire-thresholds.md",
            "Considering the code of conduct in the risk assessment": "docs/40-supply-chain-sustainability/setup/supplier-code-of-conduct.md",
            "Understand the repository": "docs/40-supply-chain-sustainability/supplier-repository/repository-overview.md",
            "How to import your suppliers": "docs/40-supply-chain-sustainability/supplier-repository/import-suppliers.md",
            "Understand your supplier page": "docs/40-supply-chain-sustainability/supplier-repository/supplier-profile.md",
            "Exporting Your Data from the Repository": "docs/40-supply-chain-sustainability/supplier-repository/export-supplier-data.md",
            "This is how you update supplier data through imports": "docs/40-supply-chain-sustainability/supplier-repository/update-suppliers-through-import.md",
            "Are your suppliers having trouble logging in?": "docs/40-supply-chain-sustainability/supplier-repository/supplier-login-troubleshooting.md",
            "Sending Requests to Suppliers in the Supply Chain Module": "docs/40-supply-chain-sustainability/supplier-requests/sending-requests.md",
            "The risk assessment logic": "docs/40-supply-chain-sustainability/risk-assessment/risk-assessment-logic.md",
            "Understand your supplier abstract risk scoring": "docs/40-supply-chain-sustainability/risk-assessment/abstract-risk-score.md",
            "Understand your supplier concrete risk scoring": "docs/40-supply-chain-sustainability/risk-assessment/concrete-risk-score.md",
            "How to send your supplier code of conduct": "docs/40-supply-chain-sustainability/actions-and-measures/code-of-conduct-approval.md",
            "How to send self-assessment questionnaires to your suppliers?": "docs/40-supply-chain-sustainability/actions-and-measures/self-assessment-questionnaires.md",
            "Understand your supplier risk priority": "docs/40-supply-chain-sustainability/risk-assessment/risk-priority.md",
            "How to send preventative measures": "docs/40-supply-chain-sustainability/actions-and-measures/preventative-measures.md",
            "How to request remedial actions": "docs/40-supply-chain-sustainability/actions-and-measures/remedial-actions.md",
            "How to mark a supplier as safe": "docs/40-supply-chain-sustainability/risk-assessment/safe-supplier-status.md",
            "How to set up your grievance mechanism": "docs/40-supply-chain-sustainability/incidents-and-grievances/grievance-mechanism.md",
            "How to add an incident manually?": "docs/40-supply-chain-sustainability/incidents-and-grievances/add-incident.md",
            "Understand your incident page": "docs/40-supply-chain-sustainability/incidents-and-grievances/incident-page.md",
            "How to create a BAFA report": "docs/40-supply-chain-sustainability/reporting/bafa-report.md",
            "How to deal with requests coming through Daato": "docs/40-supply-chain-sustainability/supplier-requests/supplier-facing-request-handling.md",
            "Guide to Handling Requests in EQS Sustainibility Cockpit – Supply Chain Sustainability Module": "docs/40-supply-chain-sustainability/supplier-requests/request-handling.md",
        }
        return supply.get(title, "docs/40-supply-chain-sustainability/overview.md")

    if category == "VSME":
        vsme = {
            "VSME Module – Roles & Permissions Guide": "docs/50-vsme/roles-and-permissions.md",
            "Create a new VSME report": "docs/50-vsme/reporting/create-report.md",
            "Importing CO2 Data into a VSME report": "docs/50-vsme/reporting/import-co2-data.md",
            "VSME - Basic Module": "docs/50-vsme/reporting/basic-module.md",
            "VSME - Comprehensive Module": "docs/50-vsme/reporting/comprehensive-module.md",
            "VSME report, step 1: Determine the scope": "docs/50-vsme/reporting/determine-scope.md",
            "VSME report, step 2: Prepare the data collection": "docs/50-vsme/reporting/prepare-data-collection.md",
            "VSME report, step 2 (1): Data point definitions": "docs/50-vsme/reporting/datapoint-definitions.md",
            "VSME report, step 2 (2): Different consolidation circles": "docs/50-vsme/reporting/consolidation-circles.md",
            "VSME report, step 2 (3): User assignments": "docs/50-vsme/reporting/user-assignments.md",
            "VSME report, step 2 (4): Collection methods": "docs/50-vsme/reporting/collection-methods.md",
            "VSME report, step 3: collect data for all data points": "docs/50-vsme/reporting/collect-data.md",
            "VSME report, step 4: writing the final report": "docs/50-vsme/reporting/write-final-report.md",
            "Reusing ESRS Data for Your VSME Reporting": "docs/50-vsme/reporting/reuse-esrs-data.md",
            "Your Sustainability profile": "docs/50-vsme/sustainability-profile/profile-overview.md",
        }
        return vsme.get(title, "docs/50-vsme/overview.md")

    if category == "Reduction Planner":
        reduction = {
            "How to set Reduction Targets": "docs/60-reduction-planner/targets/set-reduction-targets.md",
            "What is the Business as Usual (BAU) forecast?": "docs/60-reduction-planner/baseline-and-forecast/business-as-usual-forecast.md",
            "Start Your Reduction Plan": "docs/60-reduction-planner/planning/start-reduction-plan.md",
            "About CO2 Reduction Planning and SBTi": "docs/60-reduction-planner/planning/reduction-planning-and-sbti.md",
            "About Reduction Targets and SBTi alignment": "docs/60-reduction-planner/targets/sbti-alignment.md",
            "About Carbon Price and how to use it": "docs/60-reduction-planner/planning/carbon-price.md",
        }
        return reduction.get(title, "docs/60-reduction-planner/overview.md")

    return f"docs/90-reference/unmapped/{clean_slug(title)}.md"


def add_dynamic_page(pages: dict[str, Page], target: str, source: SourceArticle) -> None:
    if target in pages:
        return
    rel_parts = Path(target).parts
    module_by_dir = {
        "00-platform": "Platform",
        "10-esrs": "ESRS",
        "20-co2-footprint": "CO2 Footprint",
        "30-eu-taxonomy": "EU Taxonomy",
        "40-supply-chain-sustainability": "Supply Chain Sustainability",
        "50-vsme": "VSME",
        "60-reduction-planner": "Reduction Planner",
        "90-reference": "Reference",
    }
    module = module_by_dir.get(rel_parts[1], rel_parts[1].replace("-", " ").title()) if len(rel_parts) > 2 else "Reference"
    flow = rel_parts[2].replace("-", " ").title() if len(rel_parts) > 3 else ""
    pages[target] = page(target, source.title, module, flow)


def strip_source_markdown(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                lines = lines[index + 1 :]
                break
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].startswith("# "):
        lines.pop(0)
    while lines and not lines[0].strip():
        lines.pop(0)
    stripped: list[str] = []
    for line in lines:
        if line.startswith("Source: "):
            continue
        if line.startswith("Path: "):
            continue
        stripped.append(line)
    return "\n".join(stripped).strip()


LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)]+)(\))")


def rewrite_relative_links(body: str, source_path: Path, target_path: Path) -> str:
    def replace(match: re.Match[str]) -> str:
        prefix, link, suffix = match.groups()
        if "://" in link or link.startswith("#") or link.startswith("mailto:") or link.startswith("tel:"):
            return match.group(0)
        link_target, fragment = (link.split("#", 1) + [""])[:2] if "#" in link else (link, "")
        resolved = (source_path.parent / link_target).resolve()
        relative = os.path.relpath(resolved, target_path.parent.resolve()).replace(os.sep, "/")
        if fragment:
            relative = f"{relative}#{fragment}"
        return f"{prefix}{relative}{suffix}"

    return LINK_RE.sub(replace, body)


def source_body(source: SourceArticle, target_rel: str) -> str:
    source_path = SOURCE_ROOT / source.markdown_path
    target_path = ROOT / target_rel
    text = source_path.read_text(encoding="utf-8")
    body = strip_source_markdown(text)
    body = rewrite_relative_links(body, source_path, target_path)
    return body.strip()


def write_page(page_def: Page, sources: list[SourceArticle]) -> None:
    path = ROOT / page_def.path
    path.parent.mkdir(parents=True, exist_ok=True)
    source_paths = [f"docs/99-source-freshdesk/{source.markdown_path}" for source in sources]
    lines = [
        "---",
        f"title: {json.dumps(page_def.title, ensure_ascii=False)}",
        f"module: {json.dumps(page_def.module, ensure_ascii=False)}",
        f"flow: {json.dumps(page_def.flow, ensure_ascii=False)}",
        "status: scaffolded-for-codebase-enrichment",
        f"source_count: {len(sources)}",
    ]
    if source_paths:
        lines.append("source_articles:")
        lines.extend(f"  - {json.dumps(item, ensure_ascii=False)}" for item in source_paths)
    else:
        lines.append("source_articles: []")
    lines.extend(
        [
            "---",
            "",
            f"# {page_def.title}",
            "",
            "## Purpose",
            "",
            page_def.purpose,
            "",
            "## User Roles And Permissions",
            "",
            "To be enriched from the codebase.",
            "",
            "## Entry Points",
            "",
            "To be enriched from the codebase.",
            "",
            "## Main User Flow",
            "",
            "To be enriched from the codebase.",
            "",
            "## System Behavior",
            "",
            "To be enriched from the codebase.",
            "",
            "## Data Model",
            "",
            "To be enriched from the codebase.",
            "",
            "## States And Statuses",
            "",
            "To be enriched from the codebase.",
            "",
            "## Validation And Error Handling",
            "",
            "To be enriched from the codebase.",
            "",
            "## Imports, Exports, And Integrations",
            "",
            "To be enriched from the codebase.",
            "",
            "## Notifications",
            "",
            "To be enriched from the codebase.",
            "",
            "## Edge Cases",
            "",
            "To be enriched from the codebase.",
            "",
            "## Source Evidence",
            "",
        ]
    )
    if sources:
        for source in sources:
            rel_source = os.path.relpath(SOURCE_ROOT / source.markdown_path, path.parent).replace(os.sep, "/")
            lines.append(f"- [{source.title}]({rel_source})")
    else:
        lines.append("- No Freshdesk source article mapped yet.")

    lines.extend(["", "## Code Exploration Checklist", ""])
    lines.extend(f"- {item}" for item in page_def.checklist)

    if sources:
        lines.extend(["", "## Imported Freshdesk Content", ""])
        for source in sources:
            lines.extend(
                [
                    f"### {source.title}",
                    "",
                    f"Freshdesk source: [{source.source_url}]({source.source_url})",
                    "",
                    source_body(source, page_def.path),
                    "",
                ]
            )

    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_indexes(pages: dict[str, Page], assigned: dict[str, list[SourceArticle]]) -> None:
    docs_index = DOCS_ROOT / "INDEX.md"
    grouped: dict[str, list[Page]] = {}
    for page_def in pages.values():
        grouped.setdefault(page_def.module, []).append(page_def)
    module_order = {
        "Platform": 0,
        "ESRS": 1,
        "CO2 Footprint": 2,
        "EU Taxonomy": 3,
        "Supply Chain Sustainability": 4,
        "VSME": 5,
        "Reduction Planner": 6,
        "Reference": 9,
    }

    lines = [
        "# Canonical Daato Product Wiki",
        "",
        "This is the normalized module -> flow -> feature structure generated from the public Freshdesk export.",
        "",
    ]
    for module in sorted(grouped, key=lambda item: (module_order.get(item, 99), item)):
        lines.extend([f"## {module}", ""])
        for page_def in sorted(grouped[module], key=lambda item: item.path):
            rel = os.path.relpath(ROOT / page_def.path, DOCS_ROOT).replace(os.sep, "/")
            count = len(assigned.get(page_def.path, []))
            suffix = f" ({count} source article{'s' if count != 1 else ''})"
            lines.append(f"- [{page_def.title}]({rel}){suffix}")
        lines.append("")
    docs_index.write_text("\n".join(lines), encoding="utf-8")

    root_readme = ROOT / "README.md"
    root_readme.write_text(
        "\n".join(
            [
                "# Daato Product Knowledge Base",
                "",
                "Canonical Markdown wiki for EQS Sustainability Cockpit / Daato.",
                "",
                "## Structure",
                "",
                "- [docs/INDEX.md](docs/INDEX.md): canonical module -> flow -> feature index",
                "- [docs/99-source-freshdesk](docs/99-source-freshdesk): immutable Freshdesk source export",
                "- [docs/SOURCE_MAP.md](docs/SOURCE_MAP.md): mapping from Freshdesk articles to canonical pages",
                "- [STRUCTURE_PROPOSAL.md](STRUCTURE_PROPOSAL.md): rationale for the structure",
                "",
                "## Refresh Workflow",
                "",
                "1. Refresh public Freshdesk source material with `python3 tools/export_freshdesk.py`.",
                "2. Rebuild the canonical tree with `python3 tools/build_canonical_docs.py`.",
                "3. Enrich canonical pages from codebase analysis, using the Freshdesk material as source evidence.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_source_map(sources: list[SourceArticle], targets: dict[str, str], pages: dict[str, Page]) -> None:
    lines = [
        "# Freshdesk To Canonical Source Map",
        "",
        "Every public Freshdesk article is preserved under `docs/99-source-freshdesk` and mapped to a canonical page.",
        "",
        "| Freshdesk Article | Original Category | Canonical Page |",
        "| --- | --- | --- |",
    ]
    for source in sources:
        target = targets[source.article_id]
        source_rel = f"99-source-freshdesk/{source.markdown_path}"
        target_rel = os.path.relpath(ROOT / target, DOCS_ROOT).replace(os.sep, "/")
        lines.append(
            f"| [{source.title}]({source_rel}) | {source.category} / {source.folder} | "
            f"[{pages[target].title}]({target_rel}) |"
        )
    (DOCS_ROOT / "SOURCE_MAP.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def clean_canonical_dirs() -> None:
    for name in CANONICAL_DIRS:
        path = DOCS_ROOT / name
        if path.exists():
            shutil.rmtree(path)
    for file_name in ["INDEX.md", "SOURCE_MAP.md"]:
        path = DOCS_ROOT / file_name
        if path.exists():
            path.unlink()


def main() -> int:
    if not METADATA_PATH.exists():
        raise SystemExit(f"Missing source metadata: {METADATA_PATH}")

    sources = read_sources()
    pages = dict(STATIC_PAGES)
    assigned: dict[str, list[SourceArticle]] = {}
    targets_by_source: dict[str, str] = {}

    for source in sources:
        target = target_for_source(source)
        add_dynamic_page(pages, target, source)
        assigned.setdefault(target, []).append(source)
        targets_by_source[source.article_id] = target

    clean_canonical_dirs()
    for page_def in sorted(pages.values(), key=lambda item: item.path):
        write_page(page_def, assigned.get(page_def.path, []))

    write_indexes(pages, assigned)
    write_source_map(sources, targets_by_source, pages)
    print(f"wrote {len(pages)} canonical pages from {len(sources)} source articles")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
