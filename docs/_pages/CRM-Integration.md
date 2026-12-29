---
title: "CRM Integration"
permalink: /CRM-Integration/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

A CRM integration opens a web page for the agent when a contact arrives. The page can be a CRM record, a knowledge base or your own application. It opens in a tab inside ConnectPath or in a new browser tab. You can put contact attributes in the address, so the page shows the right customer.

This integration only opens a page. To create or update CRM records from contacts, see [Microsoft Dynamics Integration](/Microsoft-Dynamics-Integration/) or [Salesforce](/salesforce/).

## Before you start

- You need edit permission for **Integrations**. See [Permission Groups](/Permission-Groups/).
- Check whether the site allows other sites to embed it. Many sites block this. If yours does, set **Browser Tab** to **Yes** in the settings below.
- If you use attributes in the address, set them in your Amazon Connect flow before the contact reaches an agent.

## Add an integration

1. Go to **Settings** > **Addons** > **Integrations / Extensions**.
2. On the **CRM Integration** card, choose **CONFIGURE**.
3. Choose **Add Integration** and fill in the form.
4. Save the integration, then [test it](#test-an-integration).

| Field | What to enter |
|---|---|
| **Name** | A name for the integration. Required. |
| **Tab Name** | The name that agents see on the tab. Required, and it must be unique. |
| Template list | Optional. Fills in **URL** with a starting address for Salesforce or ServiceNow. |
| **URL** | The address to open. Required. |
| **Type** | A label of your choice. Required. The value `CUSTOMER` has a special use: see [Open a page from a customer profile](#open-a-page-from-a-customer-profile). |
| **Queues** | The queues that the integration applies to. Leave it empty for all queues. |
| **Channels** | **Chat**, **Voice**, **Email**, **Sms** or **Task**. Leave it empty for all channels. |
| **Direction** | **Inbound** or **Outbound**. Leave it empty for both. |
| **Browser Tab** | **No** opens the page in a tab inside ConnectPath. **Yes** opens it in a new browser tab. |

## Use contact attributes in the address

Put the attribute name in double curly braces. For example, if your flow sets an attribute called `customerId`:

{% raw %}
```
https://crm.example.com/customers?id={{customerId}}
```
{% endraw %}

- The name must match the attribute exactly, including upper and lower case.
- If the contact doesn't have the attribute, its place in the address is left empty.

Your flow can get a value from a Lambda function or from Customer Profiles and save it as an attribute. For example, it can look up the caller's number and save the CRM record ID.

## Use a template

The templates cover Salesforce accounts, contacts, opportunities, leads and quotes, and ServiceNow accounts, contacts, incidents and cases.

A template is only a starting point. After you choose one:

1. Replace `yoursubdomainhere` with your own Salesforce or ServiceNow subdomain.
2. Replace the sample text inside the double curly braces with the name of your own attribute.
3. Open a real record in your CRM and compare its address with the one in **URL**.

## Limits

- You can have up to 20 integrations.
- Each queue can have up to 5. An integration with no queue selected counts towards every queue.

## Test an integration

1. In the list of integrations, choose **Test Integration**.
2. If the address uses attributes, enter a sample value for each one.
3. Choose **Test**.

If the page stays blank or shows an error, the site may be blocking embedding. Edit the integration and set **Browser Tab** to **Yes**.

Then test with a real contact in each channel you selected.

## What agents see

- With **Browser Tab** set to **No**, the page appears as a tab in **Engage** while the contact is active.
- With **Browser Tab** set to **Yes**, the page opens when the agent accepts the contact, or when an outbound call connects. The browser must allow pop-ups from ConnectPath.

## Open a page from a customer profile

Set **Type** to `CUSTOMER`, in capitals, to open the page from a customer profile instead of from a contact:

- The customer profile shows a button with the **Tab Name**. It opens the page in a new browser tab.
- The values in double curly braces come from the customer profile's attributes, not from the contact.
- The page doesn't open when a contact arrives.
