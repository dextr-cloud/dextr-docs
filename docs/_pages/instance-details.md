---
title: "Instance Details"
permalink: /instance-details/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

**Instance Details** holds the settings that apply to everyone in your ConnectPath instance. Go to **Settings** > **Setup** > **Instance Details**.

## Before you start

| To do this | You need |
| --- | --- |
| Open the page | **General**: View |
| Change a setting | **General**: Edit |
| Change a text field that has a pencil icon, such as **Company Name** or **Reporting Bucket** | **General**: Edit and **Integration**: Edit |

Permissions are set in [Permission Groups](/Permission-Groups/).

## Brand

**Logo** replaces the logo that all users see. Use a JPG or PNG file. The suggested size is 150px x 65px. Choose the file, then **Save**. Use **Remove** to delete your logo.

## Account

| Setting | What it is |
| --- | --- |
| **Directory** | How users sign in: **Local** or **SAML**. |
| **SAML Auth Url** | The sign-in address of your identity provider. Shown only when **Directory** is **SAML**. |
| **AWS Account ID**, **Connect Instance Alias**, **Connect Instance ID**, **Region** | Details of the connected Amazon Connect instance. Read-only. |
| **Cognito Pool ID** | An identity pool that ConnectPath uses. Leave it as it is unless ConnectPath support asks you to change it. |
| **Company Name**, **Admin Name**, **Admin Email** | Your company and the main administrator. |
| **Reporting Bucket** | The Amazon S3 bucket that ConnectPath uses for reports. ConnectPath must be able to write to it. |
| **Timezone** | The time zone for closure events, contact times and activity exports. You cannot create a [closure event](/Implementing-Adhoc-Holiday-Closures-in-ConnectPath/) until this is set. |

## Calls

### Default Country

The country selected in the softphone when an agent opens it.

### Presented not Answered

Decides what happens when a contact is offered to an agent and the agent does not answer.

| Option | Result |
| --- | --- |
| **Forced Release** | The agent stays in the missed state until they change their own status. This is the default. |
| **ACW** | The agent becomes available after their After Call Work time. |
| **Custom** | The agent becomes available after the number of seconds in **Duration**. The minimum is 1. If you leave it blank, ConnectPath uses 30. |

**Label** changes the name of this status as agents and their team see it.

### Multiple Outbound Queues

Choose the queues that agents can use for outbound calls. To pick a queue, an agent needs the **Change Outbound Queue** permission. Agents only see queues that are also in their routing profile.

### Enable Voice call Monitoring

Turns on voice monitoring inside ConnectPath. Users must sign out and sign in again after you change it. See [Silent Monitoring](/Enabling-Silent-Monitoring/).

### Abandoned Call Threshold

The number of **Seconds** a caller must wait before a hang-up counts as abandoned. The default is 20. This setting needs **Get Metrics V2**.

### Get Metrics V2

Turns on the newer Amazon Connect metrics. Collection starts when you turn it on. Earlier data is not added.

## Outbound messaging

| Setting | What it does |
| --- | --- |
| **Outbound messages** | Lets agents start SMS conversations. Choose the contact flow that assigns the message to the agent. See [Outbound SMS](/outbound-sms/). |
| **Outbound Channels** | **Default Email** and **Default Sms** set the webhook used to send each type of message. |
| **Alternate Email Sender** | Adds other sender addresses for email. See [Alternate Email Sender](/alternate-email-sender/). |
| **Legacy Webhook Channel Behavior** | When on, agents cannot end an SMS or email conversation during its first 120 seconds. |

## Contact screen

### Default Contact Tab

The tab that opens when an agent accepts a contact: **Details**, **Customer Profiles**, **Cases** or **Guided Flow**. The default is **Details**. This setting overrides the choice an agent makes in [My Preferences](/my-preferences/).

### Contact Details Tabs

The order of the tabs in contact details. Move a tab up or down, then **Save**. The first tab that the agent can see is the one that opens. This setting changes the order only. It does not hide tabs.

The default order is CRM, customer notes, contact notes, related activity.

### Segregate Notes

When on, the customer notes tab shows only notes about the customer's phone number or address, and the contact notes tab shows only notes about that contact.

### Sort Chat Conversations By

| Option | Order |
| --- | --- |
| **Creation Time** | Oldest conversation first. This is the default. |
| **Idle Time** | By how recently the conversation was active. |
| **Customer Awaiting Response** | The customer who has waited longest for a reply is first. |

### Contact Status Bar

Adds a bar that shows the status of each active contact separately.

### Directory Search Type

| Option | Result |
| --- | --- |
| **Default** | Agents search the Amazon Connect quick connects available to them. |
| **Channel Filter** | ConnectPath loads quick connects from the whole instance and adds a **Status** column to the search results. |

## Guided flows

| Setting | What it does |
| --- | --- |
| **Enable Guided Flows** | Keeps the **Guided Flow** tab active at all times. When off, the tab works only during a contact. Users must sign out and sign in again after you change it. |
| **Guided Flow** / **Entry flow** | The flow that opens by default. |
| **Filter for Guided Flows** | Shows only flows whose name contains this text, both on this page and in the agent's list. Capital and small letters are treated the same. |

## Attribute filters

Use these filters to **hide** attributes that agents don't need to see. Every attribute you list is hidden. Attributes that are not listed stay visible.

| Filter | Where listed attributes are hidden |
| --- | --- |
| **Contact Attributes Filter** | Contact details and the incoming contact window |
| **Task Attributes Filter** | The task panel |

To hide an attribute:

1. Choose **Add New**.
2. Type the attribute name exactly as it is in Amazon Connect. Capital and small letters must match.
3. Choose **Save**.

To show it again, choose **Delete** next to its name.

A filter changes only what ConnectPath displays. The attribute stays on the contact record in Amazon Connect, so don't use a filter as a security control.

## JSON Path Extractors

Some bots and systems send messages as JSON. A path tells ConnectPath which value to show in chat and voice transcripts in place of the full JSON.

Write the path with dots between the levels, for example `object1.object2.object3`. Choose **Add New**, type the path, then **Save**.

If a JSON message has none of your paths, the transcript shows "No path found for this JSON message".

## Customer Profiles Custom View

When on, the **Customer Profiles** tab uses the ConnectPath view. You can then turn each of these buttons on or off:

- **Show Integrations Button**
- **Show Call Button**
- **Show Send SMS Button**
- **Show Send Email Button**
- **Show Edit Button**

A button that you turn off is still visible, but agents cannot use it.

## Inactivity Settings

Changes an agent's status when they are away from their computer. This setting is shown only to instance admins and members of the Admin permission group.

1. Turn on **Inactivity Settings**.
2. Choose the **Agent State** to use.
3. Set **Minutes** from 1 to 30.
4. Choose **Save**.

ConnectPath uses the browser's idle detection, so the browser may ask the agent for permission. Locking the screen also counts as inactive. The change reaches each agent the next time they sign in or refresh the page.

## Comprehend Integration

Uses Amazon Comprehend to read email, SMS and chat text and save what it finds as attributes on the contact.

## QuickSight Pricing Mode

Shown only when historical reports are set up. Choose **Per Session** (the default) or **Prepaid Capacity** to match your Amazon QuickSight pricing. See [Historical Reports](/Historical-Reports-V2/).

## Get help

If a setting does not save or does not take effect, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
