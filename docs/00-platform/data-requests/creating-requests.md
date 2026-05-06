---
title: "Creating Data Requests"
module: "Platform"
flow: "Data Requests"
status: enriched-from-codebase-platform-pass
source_count: 2
source_articles:
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080945-how-to-request-data.md"
  - "docs/99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000315448-best-practices-for-requesting-data-through-the-daato-system.md"
---

# Creating Requests

## Purpose

Creating a request lets a user ask another person to provide or confirm data for a specific report page, selected data points, selected activities, or a module-specific task.

## Who Can Use It

Request creation is available from module pages and collaboration flows that open the request drawer. The available recipients and request types depend on the module, current page, selected entity, feature flags, and user permissions.

## Where To Find It

Requests are created from module pages through the request drawer. In most module workflows, the user starts from the page or data block where the data lives and clicks **Request data** or the relevant request/collaboration action.

The general request list is opened with the **Requests** button in the top global navigation. That page is mainly for finding and following existing requests; new requests usually start from the module context.

## How It Works

The request drawer pre-fills the module, page, report, selected data points, and sometimes selected activities. The creator chooses one or more recipients, enters a title, sets a due date, and can add a message.

The default due date is seven days from the current day. The send action stays disabled until the request has a title, a due date, and at least one selected recipient or item.

The drawer can also create a new contributor directly when the needed recipient does not exist. In some flows it stores a company name for request display. For ESRS stakeholder-related requests it can load internal and external stakeholder groups.

## Cases And Rules

- The current user is excluded from the recipient list.
- Entity approvers can be excluded from recipient choices when the entity-role-separation feature flag is enabled.
- A request can target one user or multiple users, depending on how the drawer is opened.
- A request can include selected data points, selected activity IDs, a full page, or a module-specific request type.
- Some requests are marked as collaborator requests or forwarded requests.
- ESRS routes distinguish data collection, disclosure, and IRO-related request modules based on the current URL.
- EU Taxonomy and custom reporting routes are mapped to specific module names.
- Recurring requests require a positive interval count and a unit of day, week, month, or year.
- If a recurring request is created with a due date in the past, the backend rejects it.

## Information Saved

A request stores the original report, request report, selected page, selected data points, contributor, due date, title, optional message, creator, module, request type, recurrence details, and module-specific metadata.

## Notifications And Side Effects

Creating a request usually triggers a new request notification to the recipient. Recurring requests also trigger a scheduled-request notification to the creator when the next scheduled request is created.

## Implementation References

- Request drawer: `apps/frontend/src/components/Drawer/customDrawers/RequestDrawer.tsx`
- Contributor and user context: `apps/frontend/src/context/ContributorsContext.tsx`, `apps/frontend/src/context/UsersContext.tsx`
- Request create endpoint: `apps/api/src/app/request/request.controller.ts`
- Create DTO: `apps/api/src/app/request/dto/create-request.dto.ts`
- Create handler: `apps/api/src/app/request/commands/handlers/create-request.handler.ts`
- Request created mail/event handlers: `apps/api/src/app/request/events/handlers/request-created.handler.ts`, `apps/api/src/app/request/events/handlers/recurring-request-created.handler.ts`

## Source Evidence

- [How to request data?](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000080945-how-to-request-data.md)
- [Best Practices for Requesting Data Through the Daato System](../../99-source-freshdesk/content/general-settings-and-configuation/data-requests-review-and-validation/103000315448-best-practices-for-requesting-data-through-the-daato-system.md)

## Imported Freshdesk Content

### How to request data?

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000080945-how-to-request-data-](https://daato.freshdesk.com/en/support/solutions/articles/103000080945-how-to-request-data-)

You can request data from anyone. Wherever you can enter data, you can also send a request to someone with the information in hand to fill it up.

To do so, click on the “Request data” button on the top right of the data block. In this example, we will be requesting carbon emission targets.

![Image](../../99-source-freshdesk/assets/articles/103000080945/image-001.png)

On the window that appears on the right, you can specify to whom the request should be sent, the deadline of the request and add a description to give your data provider context on the data points.

![Image](../../99-source-freshdesk/assets/articles/103000080945/image-002.png)

Once you click send, you can access the request through the **Requests** button in the top global navigation, under the **Sent** tab. It will be marked as **Pending** until your data provider opens the link they received and fills out the required information. You can access the request details by clicking on it.

![Image](../../99-source-freshdesk/assets/articles/103000080945/image-003.png)

Once on the request page, you have access to all the details. This is exactly the page the person you requested data from will be seeing.

![Image](../../99-source-freshdesk/assets/articles/103000080945/image-004.png)

And this is what they will be seeing in their email inbox.

![Image](../../99-source-freshdesk/assets/articles/103000080945/image-005.png)

### Best Practices for Requesting Data Through the Daato System

Freshdesk source: [https://daato.freshdesk.com/en/support/solutions/articles/103000315448-best-practices-for-requesting-data-through-the-daato-system](https://daato.freshdesk.com/en/support/solutions/articles/103000315448-best-practices-for-requesting-data-through-the-daato-system)

To ensure smooth and efficient data requests through the Daato system, it's important to follow a few best practices. These steps have been shown to improve response rates and reduce technical issues. Below, we provide guidance on how to manage the process effectively, including a sample heads-up email for your use.


#### **1. Send a Heads-Up Email in Advance**

Our experience with all customers shows that sending a personal email in advance, notifying the recipient about an upcoming data request through Daato, significantly increases the chances of receiving a timely response. This email serves as a polite reminder and helps the recipient prepare for your formal request.


#### **2. Whitelisting Daato Domains to Avoid Delivery Issues**

Emails sent through the Daato platform may occasionally be blocked by the recipient’s IT security settings. To prevent this, we strongly recommend asking the recipient’s IT team to whitelist Daato’s domains. Including this request in your heads-up email can help ensure that the data request is received. The domains that should be whitelisted are:

- `*.daato.app/*`
- `*.daato.io/*`
- `*.daato.io/*`


#### **3. Request Confirmation if the Email Is Not Received**

In your heads-up email, it is helpful to ask the recipient to notify you if they do not receive the formal request through Daato. This allows you to stay on top of any potential delivery issues and follow up if needed.


#### **4. Email Tracking and Delivery Notifications**

Daato includes an email tracking system that will notify you if your email is not delivered. If an issue occurs, you’ll receive a notification so that you can take corrective action promptly.


### **Example Heads-Up Email**


---

**Subject:** Upcoming Data Request via Daato

Dear [Recipient Name],

I hope this message finds you well. I wanted to give you a quick heads-up that I’ll be sending you a data request through the Daato platform shortly.

To ensure the email arrives without any issues, I kindly ask your IT team to whitelist the following domains:

- `*.daato.app/*`
- `*.daato.io/*`
- `*.daato.io/*`

If you don’t receive the request, please let me know, and I will follow up as necessary.

Thank you in advance for your help, and I look forward to your response.

Best regards,
[Your Name]


---

By following these guidelines and using the suggested email template, you can improve the likelihood of a successful data request process.

If you have any questions or need further assistance, don’t hesitate to reach out to our support team.
