---
title: "Export Patterns"
module: "Platform"
flow: "Imports And Exports"
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Export Patterns

## Purpose

Exports let users take data out of Daato for review, offline work, reporting, or further analysis. Like imports, exports are mostly owned by the relevant module.

## Who Can Use It

Export access depends on module permissions and the page where the export action is shown.

## How It Works

The frontend uses Excel helpers and export modals to generate or download files. Some exports are generated in the browser. Others ask the API to create a file and then download it through a signed URL.

When an export file is stored in S3, the frontend requests a signed download URL from the API and opens or downloads the file through that temporary URL.

## Cases And Rules

- Export content, columns, labels, and file format are module-specific.
- Some Excel exports use the current language for headers and option labels.
- Some exports are created by API handlers and returned as a file name for signed download.
- S3 download URLs are requested with a file name query parameter.
- Browser-side exports commonly use ExcelJS and file-saver style downloads.

## Information Saved

Exports usually do not create long-lived platform records. When a file is generated and stored, the relevant module or storage service owns the file name and content.

## Limits And Exceptions

There is no single platform-wide export service that defines all export behavior. Detailed export documentation should be written inside each module section.

## Implementation References

- Datapoint export modal: `apps/frontend/src/components/Modals/ExportExcelDataPointsModal.tsx`
- S3 download API: `apps/api/src/app/uploads/s3.controller.ts`, `apps/api/src/app/uploads/s3.service.ts`
- Excel helpers: `apps/frontend/src/hooks/useExcel.ts`, `apps/frontend/src/hooks/useSuppliersExcel.ts`, `apps/frontend/src/hooks/useEmissionsExcel.ts`, `apps/frontend/src/hooks/useEsrsDmReportExcel.ts`, `apps/frontend/src/hooks/useTaxonomyExcel.tsx`
- ESRS datapoint export endpoint: `apps/api/src/app/esrs/disclosure-reporting/disclosure-reporting.controller.ts`
- Double materiality export handlers: `apps/api/src/app/esrs/double-materiality/queries/handlers/export-double-materiality-report-data.handler.ts`, `apps/api/src/app/esrs/double-materiality/commands/handlers/export-double-materiality-report.handler.ts`
- Supplier and risk exports: `apps/api/src/app/suppliers/supplier.controller.ts`, `apps/api/src/app/risk/risk.controller.ts`

## Source Evidence

- No Freshdesk source article mapped yet.
