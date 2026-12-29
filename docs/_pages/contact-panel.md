---
title: "Contact Panel"
permalink: /contact-panel/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

When you select a contact in **Engage**, a panel shows information about it. The tabs in this panel depend on your permissions and on the integrations that are set up.

## Which tabs you see

**Contact Details** is always there when you have an active contact. These tabs depend on your **Amazon Connect security profile**, not on your ConnectPath permission group:

| Tab | Amazon Connect permission |
| --- | --- |
| **Customer Profiles** | View Customer Profiles |
| **Cases** | View Cases |
| **Guided Flow** | Custom views, under Agent Applications |

After an administrator changes your security profile, sign out of ConnectPath and sign in again.

Integrations can add more. See [CRM Integration](/CRM-Integration/) and [Microsoft Dynamics Integration](/Microsoft-Dynamics-Integration/).

## Contact Details

This tab shows general information about the contact, its attributes and your notes.

### Notes

- Choose **Add a note** to write a note about the contact.
- Choose **Insert Template** to start from one of your organization's [scripts](/Configuring-Scripts/).

**Customer Notes** are about the customer. **Contact Notes** are about this contact only. An administrator can separate them with **Segregate Notes** in [Instance Details](/instance-details/#segregate-notes).

### Related Activity

This list shows other contacts with the same customer. Use the search to find one.

## Customer Profiles

This tab shows the customer's Amazon Connect profile. Your organization uses one of two views:

- The Amazon Connect view.
- The ConnectPath view. An administrator turns it on with **Customer Profiles Custom View** in [Instance Details](/instance-details/#customer-profiles-custom-view).

In the ConnectPath view, you can:

- Search by full name, phone number, email address or account number.
- Add a profile with **+ Profile**, or change one with **Edit**.
- Contact the customer with **Call**, **Send email** or **Send SMS**.
- See the customer's attributes and **Contact History**.

If a button is disabled, an administrator turned it off in **Instance Details**.

## Cases

This tab shows Amazon Connect Cases. These are your organization's cases about your customers. They are not tickets for ConnectPath support. For those, see [Support](/support/).

### Create a case

1. Choose **+ Create Case**.
2. Search for the customer's profile, select it and choose **Next**.
3. Choose a **Template** and enter a **Title**.
4. Fill in the other fields of the template.
5. Choose **Submit**.

### Link a task to a case

1. While the [task](/tasks/) is connected, choose **Link Case**.
2. Select the case.
3. Choose **Submit**.

## Guided Flow

This tab shows an Amazon Connect step-by-step guide. A guide can start by itself when a contact arrives, or you can start one:

1. Choose **+ Guided Flow**.
2. Select the flow.

A message at the top tells you whether the guide belongs to the contact you have selected. Check it before you enter information, especially if you handle more than one contact.

Normally you need an active contact. If an administrator turns on **Enable Guided Flows**, you can use guides at any time. **Filter for Guided Flows** limits which flows you can choose. Both are in [Instance Details](/instance-details/#guided-flows).

## Settings for administrators

You need the **General** permission with **Edit**. All of these are in **Settings > Setup > Instance Details**.

| Setting | What it does |
| --- | --- |
| **Default Contact Tab** | The tab that opens when an agent accepts a contact. It overrides the agent's own preference. |
| **Contact Details Tabs** | The order of **CRM**, **Customer Notes**, **Contact Notes** and **Related Activity**. |
| **Segregate Notes** | Separates notes about the customer from notes about the contact. |
| **Customer Profiles Custom View** | Turns on the ConnectPath view and chooses its buttons. |
| **Enable Guided Flows** | Keeps guided flows available without a contact. |
