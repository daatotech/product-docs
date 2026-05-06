---
title: "User Management"
module: "Platform"
flow: "Access And Identity"
status: enriched-from-codebase-platform-pass
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/general-user-management/103000086168-access-and-understand-the-user-management-panel-the-roles.md"
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/general-user-management/103000086171-add-remove-or-change-roles-of-users.md"
---

# User Management

## Purpose

User management lets authorized users invite people, see existing users, review account status, assign account roles, change roles, and remove or revoke users.

## Who Can Use It

Users need user access permission to open the user management page. They need manage-all user permission to invite users, change roles, remove verified users, or revoke open invitations.

## Where To Find It

Use the **Users** button in the top global navigation. The page opens the **User management** screen with a **Users** tab, a searchable user table, an **Add** button, and a row action menu for role changes or removal.

If the user also has reporting structure access, the table can show an **Assignments** column. This column is informational. Entity, module-position, and data-provider assignments are managed from the **Reporting structure** page, not from the Users page.

## How It Works

The user list is loaded from Keycloak and enriched with Daato-specific information such as invitation delivery status and, when allowed, read-only reporting-structure assignment context. The page supports paging, searching, sorting, role display, status display, and saved table settings.

When inviting a user from the Users page, the admin clicks **Add**, enters first name, last name, and email, then chooses a role assignment. The drawer offers **Admin**, **Auditor**, **Data provider**, and **Module Specific**. Choosing **Module Specific** opens a table where the admin selects a role per enabled module. The drawer also links to Daato's delivery best practices before the invite is sent.

After the required details are filled in, the admin clicks **Invite**. Daato sends an invitation through the mail/invitation service. Existing non-isolated users are detected and returned as already existing.

The same invite drawer is reused by some reporting-structure and request flows. In those contexts, Daato can create the user while also connecting them to the entity or contributor flow that opened the drawer. That contextual assignment belongs to the originating flow, not to general user management.

When changing roles, the admin opens the row action menu and chooses **Change Role**. Daato checks whether the acting user is allowed to manage the selected role. When removing a user, Daato prevents users from deleting themselves and removes deleted users from reporting structure assignments through a user-deleted event.

## Cases And Rules

- The user list can include roles, status, and assignment context when requested by the frontend.
- The default user list excludes isolated contributors unless the caller asks for isolated users.
- Isolated contributors can only see users discovered through their allowed collaboration context.
- A user status is based on identity verification and invitation mail records. If the email is verified, the status is treated as delivered; otherwise the status can come from invitation records or fall back to processing.
- Role changes are checked against role-management rules.
- Entity, module-position, and data-provider assignments are displayed for context but edited in the reporting structure entity drawer.
- Some invitation flows force limited users into the isolated contributor role when broader module access is not allowed.
- The API rejects invalid email formats and invalid role payloads.
- Users cannot delete their own account through this flow.

## Information Saved

Core user identity and roles live in Keycloak. Daato stores user settings, mail/invitation records, and discovered isolated-user relationships. Reporting structure entities store assignments that reference user IDs.

## Notifications And Side Effects

Inviting a user triggers an invitation email through the mail service. Deleting a user emits a user-deleted event, which removes the user from reporting structure assignments and invalidates isolated-user caches when needed.

## Limits And Exceptions

Mail delivery and invitation templates are partly outside this repository. The local code shows the invitation request and related records, but not every external delivery detail.

## Implementation References

- Frontend page: `apps/frontend/src/app/routes/User.tsx`
- Invite drawer: `apps/frontend/src/components/Drawer/customDrawers/CreationUserDrawer.tsx`
- Change role drawer: `apps/frontend/src/components/Drawer/customDrawers/ChangeUserRoleDrawer.tsx`
- User context: `apps/frontend/src/context/UsersContext.tsx`
- API controller and service: `apps/api/src/app/users/users.controller.ts`, `apps/api/src/app/users/users.service.ts`
- User DTOs and settings: `apps/api/src/app/users/dto/*`, `libs/model/src/users/user-settings.ts`
- Keycloak access: `apps/api/src/app/kc/kc.service.ts`
- Role-management helper: `apps/api/src/app/common/functions/allowed-to-manage-role.ts`
- Reporting structure cleanup after user deletion: `apps/api/src/app/reporting-structure/listeners/user-deleted.listener.ts`

## Source Evidence

- [Access and understand the user management panel & the roles](../../99-source-freshdesk/content/general-settings-and-configuation/general-user-management/103000086168-access-and-understand-the-user-management-panel-the-roles.md)
- [Add, remove or change roles of users](../../99-source-freshdesk/content/general-settings-and-configuation/general-user-management/103000086171-add-remove-or-change-roles-of-users.md)

## Imported Freshdesk Content

### Access and understand the user management panel & the roles

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000086168-access-and-understand-the-user-management-panel-the-roles](https://daato.freshdesk.com/en/support/solutions/articles/103000086168-access-and-understand-the-user-management-panel-the-roles)

As an admin, you can manage all the different users on your instance, and their permissions. Click on “Users” on the top navigation menu to access the user management panel. You will see all the users active on your instance, their roles, and their status.

![Image](../../99-source-freshdesk/assets/articles/103000086168/image-001.png)

As Daato is a modular platform, there are many roles and specific permissions available. We are fully aware this can get confusing so we compiled an overview of each role and what they mean.


### **Cross-Module Roles:**

- **Admin:** Users with the highest permissions, having access to all modules and full authorization.
- **Auditor:** Users who can view all modules (except LkSG), reports, and data, including historical records, but cannot make changes.
  Auditors can add comments to datapoints and reporting paragraphs to provide feedback and initiate discussions. Within the comment function, auditors can also upload supporting files, such as documents, screenshots, or other relevant materials.
- **Data Providers:** Users with very limited access rights, only enabling reactive collaboration on data requests.


### ![Image](../../99-source-freshdesk/assets/articles/103000086168/image-002.png)


### **Module-Specific Roles:**


#### **[Roles in the EU Taxonomy Module:](../../99-source-freshdesk/content/eu-taxonomy/data-collection/103000349060-eu-taxonomy-module-roles-permissions-guide.md)**

- **EU Taxonomy Module Manager:** Users with full responsibility for the taxonomy module and the authority to assign permissions within the module.
- **EU Taxonomy Approver:** Users responsible for approving submitted data from assigned entities/sites.
- **EU Taxonomy Entity Manager:** Users responsible for entering and providing data for their assigned entities/sites within the taxonomy module.
- **EU Taxonomy Entity Approver:** Users responsible for approving the data entered by their assigned entities/sites within the taxonomy module.


#### **[Roles in the ESRS Module:](../../99-source-freshdesk/content/esrs/esrs-overview/103000353785-esrs-module-roles-permissions-guide.md)**

- **ESRS Module Manager:** Users with full responsibility for the ESRS module and the authority to assign permissions within the module.
- **ESRS Reporter:** Users responsible for and authorized to edit their assigned ESRS disclosure requirements. Assignments are made in steps 1 and 2 of the ESRS reporting workflow.
- **ESRS Entity Manager:** Users responsible for entering and providing data for their assigned entities/sites within the ESRS module.
- **ESRS **Entity** Approver:** Users responsible for approving the data entered by their assigned entities/sites within the ESRS module.


#### **Roles in the LkSG Module:**

- **LkSG Module Manager:** Users with full responsibility for the LkSG module and the authority to assign permissions within the module.
- **LkSG Supplier Relationship Manager:** Users with full responsibility for their assigned suppliers.
- **LkSG Entity Manager:** Users with full responsibility for their assigned entities and their suppliers.


#### **[Roles in the CO₂ Footprint Module:](../../99-source-freshdesk/content/co2-footprint/co2-overview/103000349070-co2-footprinting-module-roles-permissions-guide.md)**

- **CO₂ Footprint Module Manager:** Users with full responsibility for the CO₂ module and the authority to assign permissions within the module.
- **CO₂ Footprint Entity Manager:** Users responsible for entering and providing data for their assigned entities/sites within the CO₂ module.
- **CO₂ Footprint Entity Approver:** Users responsible for approving the data entered by their assigned entities/sites within the CO₂ module.


```
For detailed insights into module-specific user roles and permissions, click on the module title above to access our comprehensive guide.
```

### Add, remove or change roles of users

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000086171-add-remove-or-change-roles-of-users](https://daato.freshdesk.com/en/support/solutions/articles/103000086171-add-remove-or-change-roles-of-users)

From the user management panel, accessible from the top navigation menu, you will see all the users active on your instance, their roles, and status.

![Image](../../99-source-freshdesk/assets/articles/103000086171/image-001.png)

Add a user:

Click on “Add” in the user management panel. Once the window on the right appears, you can add their email address and specify their user role. Click on “Invite” to confirm, the user in question will receive an email invitation.

![Image](../../99-source-freshdesk/assets/articles/103000086171/image-002.png)

Remove user:

Move to the user management panel and click on  ⋮  icon, then click on “Remove user”.

![Image](../../99-source-freshdesk/assets/articles/103000086171/image-003.png)

You will be asked to confirm your action and receive a success message once you do.

![Image](../../99-source-freshdesk/assets/articles/103000086171/image-004.png)

Change role:

To change a user role, go to the user management panel and press the ⋮ icon, then click on ‘Change Role’. Once the right window appears, you can select the new role to give to the user in question.


![Image](../../99-source-freshdesk/assets/articles/103000086171/image-005.png)
