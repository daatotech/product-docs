---
title: "CO2 Roles And Permissions"
module: "CO2 Footprint"
flow: ""
status: scaffolded-for-codebase-enrichment
source_count: 1
source_articles:
  - "docs/99-source-freshdesk/content/co2-footprint/co2-overview/103000349070-co2-footprinting-module-roles-permissions-guide.md"
---

# CO2 Roles And Permissions

## Purpose

Canonical product-behavior page for CO2 Roles And Permissions. It is seeded from public Freshdesk material and prepared for deeper codebase enrichment.

## User Roles And Permissions

To be enriched from the codebase.

## Entry Points

To be enriched from the codebase.

## Main User Flow

To be enriched from the codebase.

## System Behavior

To be enriched from the codebase.

## Data Model

To be enriched from the codebase.

## States And Statuses

To be enriched from the codebase.

## Validation And Error Handling

To be enriched from the codebase.

## Imports, Exports, And Integrations

To be enriched from the codebase.

## Notifications

To be enriched from the codebase.

## Edge Cases

To be enriched from the codebase.

## Source Evidence

- [CO₂ Footprinting Module – Roles & Permissions Guide](../99-source-freshdesk/content/co2-footprint/co2-overview/103000349070-co2-footprinting-module-roles-permissions-guide.md)

## Code Exploration Checklist

- Identify frontend routes, screens, and permission gates.
- Identify backend models, services, jobs, and API endpoints.
- Document lifecycle states, validation rules, calculations, and side effects.
- Document imports, exports, notifications, integrations, and edge cases.

## Imported Freshdesk Content

### CO₂ Footprinting Module – Roles & Permissions Guide

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000349070-co%E2%82%82-footprinting-module-roles-permissions-guide](https://daato.freshdesk.com/en/support/solutions/articles/103000349070-co%E2%82%82-footprinting-module-roles-permissions-guide)

The CO2 Footprinting module offers a structured way to manage carbon-related data across an organization. Each user role: CO2 Module Manager, CO2 Entity Manager, and CO2 Entity Approver, has its own set of permissions and responsibilities. This clear distinction ensures efficient oversight, streamlined data collection, and robust review processes. In the table below, you’ll find an outline of what each role can do and how it fits within the broader CO2 Footprinting workflow.


| **CO2 Module Manager** | The highest authority for the CO2 Footprinting module across all entities. This role can manage all entities, oversee all reports, control user assignments within the module, and has full access to module settings. CO2 Module Managers can start data collection, submit data, request approvals, manage emission factors, targets and measures, and oversee related requests. They do not automatically have access to other modules without separate roles. |
| --- | --- |
| **CO2 Entity Manager** | Oversees only the specific entities (and their children) assigned to them. They can manage user assignments for those entities, fill in data, submit it, request approvals, and reopen data collection. CO2 Entity Managers also manage entity-specific emission factors, targets, measures, and settings, but cannot modify entities or data outside of their assigned scope. |
| **CO2 Entity Approver** | Responsible for reviewing and approving the CO2 data of the specific entities (and their descendants) to which they are assigned. They can access and confirm submissions, reopen data collection for these entities, and handle related requests. However, they cannot manage user assignments or submit data themselves unless given additional roles. They also do not have access beyond their assigned entities. |

Next, you'll find a detailed breakdown of each role’s permissions within the CO2 Footprinting module. This overview clarifies what actions each user type can and cannot perform, ensuring all users understand their specific responsibilities and limitations.


## CO2 Module Manager:


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities - Manage all entities - View user assignments for CO2 module for all entities - Manage user assignments for CO2 module for all entities - Be assigned to any position for CO2 module for any entity | - View user assignments for other modules - Be assigned to any position for other modules |
| Requests | - List all requests for CO2 module - List own sent and received requests - Access any own received request- Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request- View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer - Access any not-own request for CO2 module- View all data points with answers | - List or access not-own requests for other modules |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module | - Access Launchpad - Access Analytics- Manage targets - Access Data Collection- List all reports - Manage all reports - Access any report- View data for any entity - Fill in any data point for entities the user is assigned to as CO2 Reporting Manager - Request data for any data point for entities the user is assigned to as CO2 Reporting Manager - Mark any data point for entities the user is assigned to as CO2 Reporting Manager as completed - Submit data for any entity the user is assigned to as CO2 Reporting Manager - Request approval for any entity the user is assigned to as CO2 Reporting Manager - Reopen data collection for any entity the user is assigned to as CO2 Reporting Manager or that is a child of an entity the user is assigned to as ESRS Reporting Manager - Approve data for any entity the user is assigned to as CO2 Entity Approver - Access Settings- View settings for any entity - Update settings for any entity - Access Targets and measures- View targets for any entity - Manage targets for any entity - View measures for any entity - Manage measures for any entity - View scenarios for any entity - Manage scenarios for any entity - Access Emission Factors- List all Emission Factors Versions - Manage all Emission Factors Versions - Access any Emission Factors Version- List all Emission Factors - Manage all Emission Factors | - Change entity data unless given the position of Reporting Manager for CO2 for that entity - Submit data for an entity unless given the position of Reporting Manager for CO2 for that entity - Request approval for an entity unless given the position of Reporting Manager for CO2 for that entity - Reopen data collection for an entity unless given the position of Reporting Manager for CO2 for that entity or its parent entity - Approve data for an entity unless given the position of Entity Approver for CO2 for that entity |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module |  | - Access the module or any of its features |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349070/image-001.png)

![Image](../99-source-freshdesk/assets/articles/103000349070/image-002.png)


```
The CO2 Module Manager can access and edit any emission factor file as well as add new ones.
```


## CO2 Entity Manager:


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities user is assigned to along with their ancestors and descendants - Manage descendant entities of entities the user is assigned to as Reporting Manager - View user assignments for CO2 module for entities the user is assigned to as Reporting Manager and their descendants and ancestors - Manage user assignments for CO2 module for all entities the user is assigned to as Reporting Manager and their descendants - Be assigned to an Reporting Manager position for CO2 module for any entity | - View entities they are not assigned to, unless they are ancestors or descendants of those ones - View user assignments for other modules - Be assigned to any position for other modules - Be assigned to Entity Approver position for CO2 module |
| Requests | - List own sent and received requests - Access any own received request- Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request- View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer | - List or access not-own requests |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module | - Access Data Collection- List reports that include the entities user is assigned to as a Reporting Manager - Access any of these reports- Fill in any data point for entities the user is assigned to as CO2 Reporting Manager - Request data for any data point for entities the user is assigned to as CO2 Reporting Manager - Mark any data point for entities the user is assigned to as CO2 Reporting Manager as completed - Submit data for any entity the user is assigned to as CO2 Reporting Manager - Request approval for any entity the user is assigned to as CO2 Reporting Manager - Reopen data collection for any entity the user is assigned to as CO2 Reporting Manager or that is a child of an entity the user is assigned to as CO2 Reporting Manager - Access Targets and measures- View targets for entity user is assigned to as CO2 Reporting Manager - Manage targets for entity user is assigned to as CO2 Reporting Manager - View measures for entity user is assigned to as CO2 Reporting Manager - Manage measures for entity user is assigned to as CO2 Reporting Manager - View scenarios for entity user is assigned to as CO2 Reporting Manager - Manage scenarios for entity user is assigned to as CO2 Reporting Manager - Access Settings- View settings for entity user is assigned to as CO2 Reporting Manager - Update settings for entity user is assigned to as CO2 Reporting Manager - Access Emission Factors- List Emission Factors Versions for reports that include an entity user is assigned to as CO2 Reporting Manager - Access any such Emission Factors Version- List all Emission Factors that are global or belong to the entity user is assigned to as CO2 Reporting Manager - Manage Emission Factors for the entity user is assigned to as CO2 Reporting Manager | - Access Launchpad - Access Analytics - List reports that do not contain any of the entity user is assigned to as a Reporting Manager - Manage Reports - Change entity data unless given the position of Reporting Manager for CO2 for that entity - Submit data for an entity unless given the position of Reporting Manager for CO2 for that entity - Request approval for an entity unless given the position of Reporting Manager for CO2 for that entity - Reopen data collection for an entity unless given the position of Reporting Manager for CO2 for that entity or its parent entity - Approve data for an entity - View or manage targets and measures for entities user is not assigned to as CO2 Reporting Manager - View or manage settings for entities user is not assigned to as CO2 Reporting Manager - List Emission Factors Versions not related to reports that include an entity user is assigned to as CO2 Reporting Manager - Manage Emission Factors Versions - List Emission Factors belonging to other entities - Manage Emission Factors that are global or belong to other entities |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module |  | - Access the module or any of its features |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349070/image-003.png)


```
The CO2 Entity Manager can view its own reporting structure but cannot make any changes.
```

![Image](../99-source-freshdesk/assets/articles/103000349070/image-004.png)


```
Once assigned by the Module Manager, the CO2 Entity Manager can edit reports and add data for its own entity.
```


## CO2 Entity Approver:


| **Module / Page** | **User can** | **User can’t** |
| --- | --- | --- |
| Users |  | - Access Users page |
| Reporting Structure | - List all entities user is assigned to along with their ancestors and descendants - View user assignments for CO2 module for entities the user is assigned to as Entity Approver and their descendants and ancestors - Be assigned to an Entity Approver position for CO2 module for any entity | - View entities they are not assigned to, unless they are ancestors or descendants of those ones - View user assignments for other modules - Manage any entities - Manage user assignments - Be assigned to any position for other modules - Be assigned to Reporting Manager position for CO2 module |
| Requests | - List own sent and received requests - Access any own received request- Fill in all data points - Submit an answer - Reject the request - Forward the entire request to another user - Request data for any data point from another user - Access any own sent request- View all the answered data points - Cancel the request - Accept the answer - Request data correction to the answer | - List or access not-own requests |
| ESRS module |  | - Access the module or any of its features |
| CO2-Footprinting module | - Access Data Collection- List reports that include the entities user is assigned to as a Entity Approver - Access any of these reports- Approve data for any entity the user is assigned to as CO2 Entity Approver - Reopen data collection for an entity the user is assigned to as CO2 Entity Approver | - Access Launchpad - Access Analytics - Access Double Materiality - Access Gap Analysis - List reports that do not contain any of the entity user is assigned to as a Entity Approver - Manage Reports - Change entity data - Submit data for an entity - Request approval for an entity - Reopen data collection for an entity unless user is assigned to it as Entity Approver - Approve data for an entity unless user is assigned to it as Entity Approver - Access Settings - Access Targets and measures - Access Emission Factors |
| ESG Data Collection module |  | - Access the module or any of its features |
| EU Taxonomy module |  | - Access the module or any of its features |
| Supply Chain Sustainability module |  | - Access the module or any of its features |
| Custom Reporting module |  | - Access the module or any of its features |

![Image](../99-source-freshdesk/assets/articles/103000349070/image-005.png)


```
The CO2 Entity Approver is not allowed to add or edit any data but only approve any assigned information
```
