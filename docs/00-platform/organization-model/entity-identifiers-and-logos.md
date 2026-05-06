---
title: "Entity Identifiers And Logos"
module: "Platform"
flow: "Organization Model"
status: enriched-from-codebase-platform-pass
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312713-upload-your-entity-logo.md"
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312732-assign-an-id-to-your-entity.md"
---

# Entity Identifiers And Logos

## Purpose

Entity identifiers and logos add recognizable business information to an entity. Identifiers help customers map Daato entities to their own systems, and logos can make entity-specific screens and messages easier to recognize.

## Who Can Use It

Users who can edit an entity can update its internal identifier and saved logo fields. Logo upload is handled by a dedicated reporting structure upload endpoint.

## How It Works

The entity drawer can save an optional internal ID, logo URL, and logo file name. Logo files are uploaded before the entity is saved. The upload endpoint stores the file in the public Azure container and returns the URL and original file name.

## Cases And Rules

- Internal ID is optional text.
- Logo URL and logo file name are optional.
- Logo upload accepts only `.png` and `.jpg` files.
- Logo upload is limited to 20 MB.
- If no logo file is sent, the upload endpoint returns a no-logo-uploaded failure.
- Logo upload is separate from saving the entity. A successfully uploaded logo still needs to be saved on the entity to be connected to it.

## Information Saved

The entity stores `internalID`, `logoUrl`, and `logoFileName`. The uploaded file itself is stored in Azure blob storage.

## Limits And Exceptions

The logo upload endpoint is specific to reporting structure logos. It has different limits from the generic datapoint upload endpoint, which allows larger files.

## Implementation References

- Frontend entity drawer: `apps/frontend/src/components/Drawer/customDrawers/EntityCreationAndUpdateDrawer.tsx`
- Logo upload endpoint: `apps/api/src/app/reporting-structure/reporting-structure.controller.ts`
- Entity DTOs: `apps/api/src/app/reporting-structure/dto/create-entity.dto.ts`, `apps/api/src/app/reporting-structure/dto/update-entity.dto.ts`
- Azure blob naming helper: `apps/api/src/app/common/utils/azure-blob.ts`
- Entity model: `libs/model/src/reporting-structure/entity.ts`

## Source Evidence

- [Upload your entity logo](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312713-upload-your-entity-logo.md)
- [Assign an ID to your entity](../../99-source-freshdesk/content/general-settings-and-configuation/reporting-structure/103000312732-assign-an-id-to-your-entity.md)

## Imported Freshdesk Content

The imported source text below has been normalized from older wording. Current product documentation should use **entity**.

### Upload your entity logo

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312713-upload-your-entity-logo](https://daato.freshdesk.com/en/support/solutions/articles/103000312713-upload-your-entity-logo)

Here you can upload a logo for each entity. This can then be displayed in queries, for example to suppliers, as part of the email, allowing recipients to immediately understand which entity the query is coming from.

![Image](../../99-source-freshdesk/assets/articles/103000312713/image-001.png)

### Assign an ID to your entity

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000312732-assign-an-id-to-your-entity](https://daato.freshdesk.com/en/support/solutions/articles/103000312732-assign-an-id-to-your-entity)

Here you have the optional opportunity to assign a company-specific ID to your entity. This will then be displayed on the entity's card in the reporting structure.

![Image](../../99-source-freshdesk/assets/articles/103000312732/image-001.png)
