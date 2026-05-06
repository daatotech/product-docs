---
title: "EU Taxonomy Module – Roles & Permissions Guide"
source_url: "https://daato.freshdesk.com/en/support/solutions/articles/103000349060-eu-taxonomy-module-roles-permissions-guide"
article_id: "103000349060"
category: "EU Taxonomy"
folder: "Data collection"
breadcrumbs: ["EU Taxonomy", "Data collection"]
modified: "Wed, 30 Apr, 2025 at 2:32 PM"
fetched_at: "2026-05-05T10:42:47+02:00"
---

# EU Taxonomy Module – Roles & Permissions Guide

Source: [https://daato.freshdesk.com/en/support/solutions/articles/103000349060-eu-taxonomy-module-roles-permissions-guide](https://daato.freshdesk.com/en/support/solutions/articles/103000349060-eu-taxonomy-module-roles-permissions-guide)

Path: EU Taxonomy > Data collection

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

![Image](../../../assets/articles/103000349060/image-001.png)


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Requests | - List all requests for EU Taxonomy module - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer - Access any not-own request for EU Taxonomy module - View all data points with answer | - List or access not-own requests for other modules |

![Image](../../../assets/articles/103000349060/image-002.png)

![Image](../../../assets/articles/103000349060/image-003.png)


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module |  | - Access the module or any of its features |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module | - Access Launchpad - Access Data Collection - List all reports - Manage all reports - Access any report - View data for Minimum Social Safeguards - Update data for Minimum Social Safeguards - Start data collection for entities - View data for any entity - Fill in projects alignment and eligibility data for entities the user is assigned to as EU Taxonomy Reporting Manager - Request data for any data point for entities the user is assigned to as EU Taxonomy Reporting Manager - Submit data for any entity the user is assigned to as EU Taxonomy Reporting Manager - Request approval for any entity the user is assigned to as EU Taxonomy Reporting Manager - Reopen data collection for any entity the user is assigned to as EU Taxonomy Reporting Manager or that is a child of an entity the user is assigned to as EU Taxonomy Reporting Manager - Approve data for any entity the user is assigned to as EU Taxonomy Entity Approver - Access Settings - View all reporting standards - Manage all reporting standards | - Change entity data unless given the position of Reporting Manager for EU Taxonomy for that entity - Submit data for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Request approval for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity - Reopen data collection for an entity unless given the position of Reporting Manager for EU Taxonomy for that entity or its parent entity - Approve data for an entity unless given the position of Entity Approver for EU Taxonomy for that entity - Update data for minimum safeguards |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../../../assets/articles/103000349060/image-004.png)


```
The EU Taxonomy Module Manager can access the Launchpad to get an overview of all relevant details of all added entities.
```

![Image](../../../assets/articles/103000349060/image-005.png)


## **EU Taxonomy Module Approver**


|  | **Module / Page** | **User can** | **User can’t** |  |
| --- | --- | --- | --- | --- |
|  | **Users** |  | - Access Users page |  |
| **Reporting Structure** | - List all entities - View user assignments for EU Taxonomy module for all entities | - View user assignments for other modules - Be assigned to any position for any module - Manage entities - Manage user assignments |  |  |
| **Requests** | - List all requests for EU Taxonomy module - List own sent and received requests - Access any own received request - Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request - View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer - Access any not-own request for EU Taxonomy module - View all data points with answers | - List or access not-own requests for other modules |  |  |
|  |  |  |  |  |

![Image](../../../assets/articles/103000349060/image-006.png)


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

![Image](../../../assets/articles/103000349060/image-007.png)


```
The EU Taxonomy Entity Manager can only see and edit the reports assigned by the Module Manager and does not have access to the Launchpad.
```

![Image](../../../assets/articles/103000349060/image-008.png)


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

![Image](../../../assets/articles/103000349060/image-009.png)


```
The EU Taxonomy Entity Approver cannot edit any data unless specifically requested by the Entity Manager.
```
