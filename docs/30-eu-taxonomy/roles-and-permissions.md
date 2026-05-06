---
title: "EU Taxonomy Roles And Permissions"
module: "EU Taxonomy"
flow: ""
status: code-and-live-validated
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/eu-taxonomy/data-collection/103000349060-eu-taxonomy-module-roles-permissions-guide.md"
---

# EU Taxonomy Roles And Permissions

## Purpose

This page explains how EU Taxonomy access is split between global user roles, module-specific roles, and entity-level positions. The key product distinction is that user accounts and module-specific roles are managed in **Users**, while EU Taxonomy entity manager and approver positions are assigned on the entity in **Reporting structure**.

## User Roles And Permissions

- **Admin**: global administrative access, including Users, Reporting structure, and EU Taxonomy.
- **EU Taxonomy Module Manager**: can access the module, create and manage reports, start and complete data collection, view group-level and entity-level dashboards/workflows, manage EU Taxonomy positions in Reporting structure, send EU Taxonomy data requests, and access Accounting standards.
- **EU Taxonomy Module Approver**: can access and review EU Taxonomy reports and entity data, approve or request corrections where permitted, and view reporting structure assignments, but does not manage entity positions.
- **EU Taxonomy Entity Manager**: works on assigned entities, enters and updates entity-level EU Taxonomy information, sends data requests from eligible data points, and requests approval.
- **EU Taxonomy Entity Approver**: reviews assigned entity information, approves submitted entity data, or reopens it for correction.
- **Data provider**: can receive and answer data requests from **Requests**, but this is separate from being an EU Taxonomy entity manager or approver. In live validation, a Data provider user saw **Help** and **Requests** in the top navigation, but not **Modules**, **Reporting structure**, or **Users**.

## Entry Points

- To invite a user or assign a module-specific EU Taxonomy role, open the global **Users** button, click **Add**, choose **Module Specific**, and use the **EU Taxonomy** row in the role table.
- To assign a user as an EU Taxonomy Entity Manager or Entity Approver for a specific entity, open **Reporting structure**, create or edit the entity, expand **EU Taxonomy user assignments**, and use **Entity manager** or **Entity Approver**.
- To let a request-only user receive EU Taxonomy requests for a specific entity, open **Reporting structure**, edit the entity, expand **Data providers**, choose the user, click **Add data provider**, and save the entity.
- To review a user's current entity assignments, open **Users**. The Users table displays assignment chips such as **EU Taxonomy - Manager** or **EU Taxonomy - Approver**, but those assignments are not edited from that table.

## Main User Flow

1. Invite or edit the user from **Users** and choose the appropriate global or module-specific role.
2. If the user needs to work on a specific entity, go to **Reporting structure**.
3. Add or edit the entity.
4. Expand **EU Taxonomy user assignments**.
5. Add the user under **Entity manager** or **Entity Approver**.
6. Save the entity.
7. The user appears in User management with the corresponding EU Taxonomy assignment for that entity.

For a request-only recipient, invite the user from **Users** with the **Data provider** role, then add the same user under the entity's **Data providers** section in **Reporting structure**. This makes the user available in the **To** picker when another user clicks **Request data** on an EU Taxonomy question for that entity.

## System Behavior

- Module-specific role assignment controls which module-level capabilities a user has.
- Entity positions control which entities a user can work on or approve within the EU Taxonomy workflow.
- Entity assignments are stored on the reporting-structure entity and can be inherited or displayed through parent/child relationships depending on the permission.
- The entity's **Data providers** section controls which request-only users can receive explicit data requests for that entity. The live UI notes that the receiver list also includes module assignments and users from child or parent entities.
- The Users page reads and displays entity assignments, but the assignment source remains Reporting structure.

## Data Model

- Permission keys include module access, settings access, report list/create/update/delete/start/complete, entity-level dashboard/workflow access, booking and financial matrix access, request access, and Accounting standards access.
- EU Taxonomy entity assignments store a user, module, and position such as manager or approver.
- Workflow entities use these assignments to decide who can enter data, request approval, approve data, or reopen data collection.

## States And Statuses

- Users can be invited or registered.
- Reporting structure entity assignments become visible in User management after saving the entity.
- EU Taxonomy workflow actions depend on both workflow status and assignment: draft workflows can be started by module managers; in-progress entities can be completed by managers; approval/review actions are available to approvers.

## Validation And Error Handling

- The **Invite** button stays disabled until required user details and role details are filled.
- Entity assignment controls require choosing a user and adding them under the relevant position before saving the entity.
- A user without the relevant module permission cannot access the EU Taxonomy module.
- A user without the relevant entity assignment cannot perform entity-manager or entity-approver actions for that entity.
- A Data provider user who has not been added to the entity's **Data providers** section can exist as a registered user but will not appear as an EU Taxonomy request receiver for that entity.

## Imports, Exports, And Integrations

- Role and permission behavior is enforced by the shared permission model and by route guards in the frontend.
- Request access integrates with the global Requests area, where EU Taxonomy requests are listed by status and module.

## Notifications

- Invited users receive an invitation email.
- Assigned entity managers can receive data collection workflow notifications.
- Request receivers receive request notifications when an EU Taxonomy **Request data** action is sent.

## Edge Cases

- A module-specific EU Taxonomy role alone does not make the user an entity manager or entity approver for every entity. Entity positions must be assigned in Reporting structure.
- A global **Data provider** role alone does not make the user available for every EU Taxonomy question request. Add them to the relevant entity under **Data providers**.
- A user can appear in the Users table with assignment chips even though the editable source is Reporting structure.
- Existing UI copy and some old Freshdesk text may still use legacy names; the current documentation should use entity manager and entity approver for entity positions.

## Source Evidence

- [EU Taxonomy Module – Roles & Permissions Guide](../99-source-freshdesk/content/eu-taxonomy/data-collection/103000349060-eu-taxonomy-module-roles-permissions-guide.md)

## Code Exploration Checklist

- Permission model reviewed in the shared permissions helper.
- User management and Reporting structure assignment behavior validated in the live UI.
- Role descriptions aligned to module roles and entity positions.

## Imported Freshdesk Content

### EU Taxonomy Module – Roles & Permissions Guide

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000349060-eu-taxonomy-module-roles-permissions-guide](https://daato.freshdesk.com/en/support/solutions/articles/103000349060-eu-taxonomy-module-roles-permissions-guide)

In the EU Taxonomy module, every action is governed by role-based permissions. Below is a comprehensive overview of each EU Taxonomy role’s abilities and constraints, ensuring clarity on who can perform which tasks within the module. By reviewing these tables, you can easily identify the appropriate level of access for each user, helping maintain proper oversight and data integrity in the EU Taxonomy workflow.


| **Name** | **Description** |
| --- | --- |
| EU Taxonomy Module Manager | The highest authority for the EU Taxonomy module across all entities. This role can manage all entities, oversee all reports, control user assignments within the module, and has full access to module settings. Module Managers can start data collection, submit data, request approvals, and manage reporting standards. They can view and access all EU Taxonomy requests but cannot access other modules. |
| EU Taxonomy Module Approver | A specialized oversight role that focuses exclusively on approving data within the EU Taxonomy module. This role can view all entities, access all reports, and approve data for any entity. Module Approvers can see user assignments but cannot manage entities or make data submissions. They have read-only access to reporting standards and can view all EU Taxonomy requests. |
| EU Taxonomy Entity Manager | A role limited to managing specific assigned entities within the EU Taxonomy module. Entity Managers can handle data for entities they're assigned to and their descendants. They can submit data, request approval, and reopen data collection for their assigned entities. They can manage user assignments for their entities but cannot approve data or access module settings. |
| EU Taxonomy Entity Approver | A role focused on approving data for specific assigned entities only. Entity Approvers can view data for their assigned entities and approve or reopen data collection for them. They cannot submit data, request approvals, or manage entities. Their access is strictly limited to entities they're assigned to approve and their related ancestors/descendants. |

Next, you'll find a detailed breakdown of each role’s permissions within the EU Taxonomy module. This overview clarifies what actions each user type can and cannot perform, ensuring everyone understands their specific responsibilities and limitations.


## **EU Taxonomy Module Manager:**


| **Module /Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities - Manage all entities - View user assignments for EU Taxonomy module for all entities - Manage user assignments for EU Taxonomy module for all entities - Be assigned to any position for EU Taxonomy module for any entity | - View user assignments for other modules - Be assigned to any position for other modules |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-001.png)


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Requests | - List all requests for EU Taxonomy module - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer - Access any not-own request for EU Taxonomy module - View all data points with answer | - List or access not-own requests for other modules |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-002.png)

![Image](../99-source-freshdesk/assets/articles/103000349060/image-003.png)


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module |  | - Access the module or any of its features |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module | - Access Launchpad - Access Data Collection - List all reports - Manage all reports - Access any report - View data for Minimum Social Safeguards - Update data for Minimum Social Safeguards - Start data collection for entities - View data for any entity - Fill in projects alignment and eligibility data for entities the user is assigned to as EU Taxonomy Reporting Manager - Request data for any data point for entities the user is assigned to as EU Taxonomy Reporting Manager - Submit data for any entity the user is assigned to as EU Taxonomy Reporting Manager - Request approval for any entity the user is assigned to as EU Taxonomy Reporting Manager - Reopen data collection for any entity the user is assigned to as EU Taxonomy Reporting Manager or that is a child of an entity the user is assigned to as EU Taxonomy Reporting Manager - Approve data for any entity the user is assigned to as EU Taxonomy Entity Approver - Access Settings - View all reporting standards - Manage all reporting standards | - Change entity data unless given the position of Reporting Manager for EU Taxonomy for that entity - Submit data for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Request approval for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Reopen data collection for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity or its parent entity - Approve data for an entity unless given the position of Entity Approver for EU Taxonomy for that entity - Update data for minimum safeguards |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-004.png)


```
The EU Taxonomy Module Manager can access the Launchpad to get an overview of all relevant details of all added entities.
```

![Image](../99-source-freshdesk/assets/articles/103000349060/image-005.png)


## **EU Taxonomy Module Approver**


|  | **Module / Page** | **User can** | **User can’t** |  |
| --- | --- | --- | --- | --- |
|  | **Users** |  | - Access Users page |  |
| **Reporting Structure** | - List all entities - View user assignments for EU Taxonomy module for all entities | - View user assignments for other modules - Be assigned to any position for any module - Manage entities - Manage user assignments |  |  |
| **Requests** | - List all requests for EU Taxonomy module - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer - Access any not-own request for EU Taxonomy module - View all data points with answers | - List or access not-own requests for other modules |  |  |
|  |  |  |  |  |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-006.png)


```
The EU Taxonomy Module Approver does not have access to view or edit the reporting entities.
```


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| **ESRS module** |  | - Access the module or any of its features |
| **CO2-Footprinting module** |  | - Access the module or any of its features |
| **ESG Data Collection module** |  | - Access the module or any of its features |
| **EU Taxonomy module** | - Access Launchpad - Access Data Collection - List all reports - Access any report - View data for Minimum Social Safeguards - View data for any entity - Approve data for any entity - Access Settings - View all reporting standards | - Manage reports - Update data for Minimum Social Safeguards - Start data collection for entities - Change entity data - Submit data for an entity - Request approval for an entity - Manage reporting standards |
| **Supply Chain Sustainability module** |  | - Access the module or any of its features |
| **Custom Reporting module** |  | - Access the module or any of its features |


## **EU Taxonomy Entity Manager**


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities user is assigned to along with their ancestors and descendants - Manage descendant entities of entities the user is assigned to as Reporting Manager - View user assignments for EU Taxonomy module for entities the user is assigned to as Reporting Manager and their descendants and ancestors - Manage user assignments for EU Taxonomy module for all entities the user is assigned to as Reporting Manager and their descendants - Be assigned to an Reporting Manager position for EU Taxonomy module for any entity | - View entities they are not assigned to, unless they are ancestors or descendants of those ones - View user assignments for other modules - Be assigned to any position for other modules - Be assigned to Entity Approver position for EU Taxonomy module |
| Requests | - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer | - List or access not-own requests |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module |  | - Access the module or any of its features |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module | - Access Data Collection - List all reports that contain an entity user is assigned to as Reporting Manager in data collection - Access any such report - View data for any entity that user is assigned to as Reporting Manager or its descendants or ancestors - Fill in projects alignment and eligibility data for entities the user is assigned to as EU Taxonomy Reporting Manager - Request data for any data point for entities the user is assigned to as EU Taxonomy Reporting Manager - Submit data for any entity the user is assigned to as EU Taxonomy Reporting Manager - Request approval for any entity the user is assigned to as EU Taxonomy Reporting Manager - Reopen data collection for any entity the user is assigned to as EU Taxonomy Reporting Manager or that is a child of an entity the user is assigned to as EU Taxonomy Reporting Manager - View and reply to the Minimum safeguards questions | - Access Launchpad - List reports that do not contain any of the entity user is assigned to as a Reporting Manager - Manage Reports - View data for Minimum Social Safeguards - Start data collection for entities - View data for any entities user is not assigned to or that are not descendants or ancestors of such entities - Change entity data unless given the position of Reporting Manager for EU Taxonomy for that entity - Submit data for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Request approval for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Reopen data collection for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity or its parent entity - Approve data for an entity - Access settings |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-007.png)


```
The EU Taxonomy Entity Manager can only see and edit the reports assigned by the Module Manager and does not have access to the Launchpad.
```

![Image](../99-source-freshdesk/assets/articles/103000349060/image-008.png)


## **EU Taxonomy Entity Approver**


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities user is assigned to along with their ancestors and descendants - View user assignments for EU Taxonomy module for entities the user is assigned to as Entity Approver and their descendants and ancestors - Be assigned to an Entity Approver position for EU Taxonomy module for any entity | - View entities they are not assigned to, unless they are ancestors or descendants of those ones - View user assignments for other modules - Manage any entities - Manage user assignments - Be assigned to any position for other modules - Be assigned to Reporting Manager position for EU Taxonomy module |
| Requests | - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer | - List or access not-own requests |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module |  | - Access the module or any of its features |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module | - Access Data Collection - List all reports that contain an entity user is assigned to as Entity Approver in data collection - Access any such report - View data for any entity that user is assigned to as Entity Approver or its descendants or ancestors - Approve data for any entity the user is assigned to as EU Taxonomy Entity Approver - Reopen data collection for an entity the user is assigned to as EU Taxonomy Entity Approver | - Access Launchpad - List reports that do not contain any of the entity user is assigned to as a Entity Approver - Manage Reports - Change entity data - Submit data for an entity - Request approval for an entity - Reopen data collection for an entity unless user is assigned to it as Entity Approver - Approve data for an entity unless user is assigned to it as Entity Approver - Access Settings |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349060/image-009.png)


```
The EU Taxonomy Entity Approver cannot edit any data unless specifically requested by the Entity Manager.
```
