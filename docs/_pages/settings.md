---
title: "Settings"
permalink: /settings/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

The **Settings** page is where administrators configure ConnectPath. Open it from the side navigation.

You only see the items your permission group lets you view. If an item is missing, ask an administrator to check your group. See [Permission Groups](/Permission-Groups/).

Your own options, such as your softphone and notification choices, are not on this page. See [My Preferences](/my-preferences/).

**Open ConnectPath Admin**, at the top of the page, opens the [Admin portal](/admin-portal/) in a new browser tab.

## Configuration

| Item | What it does | Permission to view |
| --- | --- | --- |
| **Announcements** | Post messages to agents by queue. See [Announcements](/announcements/). | Announcements |
| **Adhoc / Holiday Closures** | Close queues for a holiday or a one-time event. See [Adhoc / Holiday Closures](/Implementing-Adhoc-Holiday-Closures-in-ConnectPath/). | Hours of operations |
| **Post Call Surveys** | Ask customers questions after a call. See [Post Call Surveys](/Post-Contact-Surveys/). | Post Call Surveys |

## Setup

| Item | What it does | Permission to view |
| --- | --- | --- |
| **Instance Details** | Logo, account details and instance-wide options. See [Instance Details](/instance-details/). | General |
| **Dispositions** | The outcomes agents choose at the end of a contact. See [Dispositions](/dispositions/). | General |
| **Custom Links** | Add websites to the ConnectPath navigation. See [Custom Links](/Custom-links-in-ConnectPath/). | Custom Links |
| **Scripts** | Prepared text for messages and notes. See [Scripts](/Configuring-Scripts/). | Scripts |
| **Webhooks** | Connect SMS, email and custom channels. See [Webhooks](#webhooks). | Channel |

## Access Control

| Item | What it does | Permission to view |
| --- | --- | --- |
| **Add / Remove Users** | Add, edit, sync and delete users. See [Users](/users/). | Users |
| **User Permissions** | Create permission groups and choose what each one can do. See [Permission Groups](/Permission-Groups/). | Security Profiles |
| **Historical Reports Permissions** | Choose who can open historical reports. See [Historical Reports](/Historical-Reports-V2/). | General |

## Addons

| Item | What it does | Permission to view |
| --- | --- | --- |
| **Integrations / Extensions** | Turn on and configure integrations. See [CRM Integration](/CRM-Integration/). | Integration |
| **Disaster Recovery** | See [Disaster Recovery](/disaster-recovery/). | Disaster Recovery. This must be granted to a group before anyone in it can see the item. |

## AWS Connect

These links open pages in the Amazon Connect admin website, each in a new browser tab. You need your own access to Amazon Connect to use them.

| Panel | Links |
| --- | --- |
| **Routing** | Contact flows, prompts, queues, hours of operation and quick connects |
| **Users** | User management, routing profiles, agent status, security profiles and agent hierarchy |
| **Channels** | Phone numbers |

## Webhooks

A webhook connects ConnectPath to a provider that sends and receives messages. You need the **Channel** permission: View to see webhooks, and Create to add one.

To add a webhook, go to **Settings** > **Setup** > **Webhooks** and choose **New Webhook**. The setup depends on the type:

| Type | Provider | Guide |
| --- | --- | --- |
| SMS | Twilio or MessageMedia | [Outbound SMS](/outbound-sms/) |
| Email | Amazon SES | [Email set-up](/emailTask/) and the [E-Mail Wizard](/E-Mail-Wizard/) |
| Custom | Your own system | [API](/api/) |

To choose which webhook sends email and SMS by default, set **Outbound Channels** in [Instance Details](/instance-details/#outbound-messaging).
