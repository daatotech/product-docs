---
title: "Import Patterns"
module: "Platform"
flow: "Imports And Exports"
status: enriched-from-codebase-platform-pass
source_count: 0
source_articles: []
---

# Import Patterns

## Purpose

Imports let users bring data into Daato from files. The platform provides shared upload building blocks, while the actual import rules are usually module-specific.

## Who Can Use It

Import access depends on the module and page where the import is offered. Platform-level upload endpoints require an authenticated user, but module screens decide who can see and use each import action.

## How It Works

The frontend has reusable file import drawers and Excel helpers. Modules use them to read files, validate rows, show issues, and submit accepted data to module-specific endpoints.

Generic uploaded files can be stored in Azure blob storage through the shared uploads endpoint. Some flows use S3 signed upload URLs instead, especially for files that need direct upload/download handling.

## Cases And Rules

- Generic uploads accept files up to 100 MB.
- Generic uploads can use the default upload path or a path provided in the URL.
- Reporting structure logo upload is separate and allows only PNG/JPG files up to 20 MB.
- S3 upload flows first ask the API for a signed upload URL, then upload the file to that URL.
- Import validation is not centralized. Each module defines its own required columns, accepted values, and error messages.
- Several Excel hooks use translations for headers and option labels, so import templates can depend on the active language.

## Information Saved

The platform upload endpoint returns uploaded file metadata. Module import endpoints then decide how imported rows are transformed into suppliers, activities, stakeholders, disclosure data, taxonomy data, or other module records.

## Limits And Exceptions

There is no single global import wizard in the platform code. Documentation for concrete import templates should live with the module that owns the imported data.

## Implementation References

- Shared upload API: `apps/api/src/app/uploads/uploads.controller.ts`, `apps/api/src/app/uploads/uploads.service.ts`
- S3 signed URLs: `apps/api/src/app/uploads/s3.controller.ts`, `apps/api/src/app/uploads/s3.service.ts`
- Generic frontend import drawer: `apps/frontend/src/components/Drawer/customDrawers/FileImportDrawer.tsx`
- Taxonomy booking upload drawer: `apps/frontend/src/components/Drawer/TaxonomyBookingUploadDrawer.tsx`
- Excel helpers: `apps/frontend/src/hooks/useExcel.ts`, `apps/frontend/src/hooks/useSuppliersExcel.ts`, `apps/frontend/src/hooks/useEmissionsExcel.ts`, `apps/frontend/src/hooks/useDecarbActivitiesExcel.ts`, `apps/frontend/src/hooks/useIroExcel.tsx`, `apps/frontend/src/hooks/useStakeholdersExcel.tsx`, `apps/frontend/src/hooks/useTaxonomyExcel.tsx`

## Source Evidence

- No Freshdesk source article mapped yet.
