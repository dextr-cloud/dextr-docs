---
title: "ConnectPath Home"
permalink: /home/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

**Home** shows real-time and historical metrics for your queues and agents. This page also explains the header and side navigation, which stay on screen as you move around ConnectPath.

You need the **Home tab** permission to open **Home**. Without it, ConnectPath opens **Customer Engagement** instead.

## Header

From left to right, the header shows:

- **Logo**: your organization's logo, or the ConnectPath logo.
- **Active contacts**: one item for each contact you are handling. An administrator controls this with **Contact Status Bar** in [Instance Details](/instance-details/).
- **Quick dial**: point to the phone icon, enter a number and select the call icon. ConnectPath opens [Engage](/engage-phone/) and starts the call.
- **Amazon Q**: opens Amazon Q. Shown only if your Amazon Connect security profile allows it.
- **Network speed**: point to the icon to see if your connection is **Good**, **Average** or **Bad**.
- **Your name and status**: select it to change your status.

### Agent status

Set your status to **Available** to receive contacts. Set it to **Offline** when you stop work. Your organization can add other statuses in Amazon Connect, such as a lunch break.

If you choose a status while you are handling a contact, it becomes your **Next status**. ConnectPath switches to it when you finish.

**Forced Release** means that a call was presented to you and you did not answer. By default, you get no new contacts until you choose another status. An administrator can change the label, or have ConnectPath make you available again, with **Presented not Answered** in [Instance Details](/instance-details/).

## Side navigation

You see only the pages your permissions and your instance allow. The full list is:

| Item | Learn more |
|---|---|
| **Home** | This page |
| **Customer Engagement** | [Engage](/engage/) |
| **Queues** | [Queue Management](/queue-management/) |
| **Active Contacts Registry** | [Active Contacts Registry](/active-contacts-registry/) |
| **SwarmControl** | [SwarmControl](/swarmcontrol/) |
| **Activity Search** | [Activity Search](/activity/) |
| **Historical Reporting V2** | [Historical Reports V2](/Historical-Reports-V2/) |
| **Directory** | [Directory](/directory/) |
| **Proactive Outreach** | [Proactive Outbound Engagement](/proactive-outbound-engagement/) |
| **Analytics** | Links to Amazon Connect metrics, contact search and reports. They open in a new tab. |
| Custom links | [Custom Links](/Custom-links-in-ConnectPath/) |

You may also see **Activity Search (legacy)** and **Historical Reporting**, the older versions of those pages.

At the bottom are **Settings**, with your version number, and your name. Select your name to open **User preferences** ([My Preferences](/my-preferences/)) or **Help & support** ([Support](/support/)), or to log out.

On most pages, a panel on the right shows your team. See [Team Status](/teamStatus/).

## Announcements

You see an announcement if it was sent to one of your queues. It can appear as:

- **Screen Pop**: a message that opens with a sound.
- **Marquee Scroller**: a scrolling row below the header.
- **Active Call Alert**: a message in the contact details.

To create or manage announcements, see [Announcements](/announcements/).

## Choose what the dashboard shows

### Filters

| Filter | When it appears |
|---|---|
| **Queue** | Always |
| **Agent** | When **Get Metrics V2** is on |
| **Channel** | When **Get Metrics V2** is on. Choose **Voice**, **Chat** or **Task**. |
| **Region** | When **Get Metrics V2** is on and your instance uses [Disaster Recovery](/disaster-recovery/) |

You can choose more than one queue, agent or channel. Use **Select All** or **Select None** to change them all at once. With Metrics V2, **Reset Filters** clears your choices.

An administrator turns on **Get Metrics V2** in [Instance Details](/instance-details/). V2 metrics are collected from the moment it is turned on. Earlier data is not added.

### Date range

Choose **Today**, **Yesterday**, **Last Hour**, **Last 4 Hours**, **Last 24 Hours**, **Last 7 Days** or **Custom**. The dashboard shows **REAL-TIME** when the range ends now and **HISTORICAL** when it ends in the past. The waiting counts in **Contacts In Queue** appear only in real time.

### Refresh and full screen

Use the icons in the toolbar to refresh the data or to show the dashboard in **Fullscreen**. After a refresh, wait a few seconds before you refresh again.

## Widgets

### At-a-glance

| Metric | Meaning |
|---|---|
| **Occupancy** | The percentage of time that agents were active on contacts |
| **Abandoned (Voice)** | The percentage of calls where the customer hung up while waiting in the queue |
| **Service Level %** | The percentage of contacts that left the queue within each time shown, such as 20 or 60 seconds |
| **Avg. Abandon Time** | The average time customers waited before they gave up |

### Agent Availability

Counts agents who are **Online**, **Available**, **Busy**, in **ACW** (after contact work) or **Not Ready**.

### Contacts In Queue

Counts the contacts waiting now, by channel. SMS, email and tasks appear only when there are some waiting. Select **Live-look** to see each waiting contact in a table. To set up Live-look, see [Implementing Live Look](/update-live-look/).

This area can also show **Contacts** totals (handled, inbound, outbound, abandoned and callbacks) and average times.

### Charts and tables

Use the menu in the lower panel to choose a view:

| View | What it shows |
|---|---|
| **Contacts** | Contacts over time |
| **Agent Performance** | A table of metrics for each agent |
| **Queue Performance** | A table of metrics for each queue |
| **Service LVL** | Service level over time. Choose a threshold from 10 to 300 seconds. |
| **Abandoned Calls** | Abandoned calls over time |
| **Durations** | Average times, such as handling time and hold time |
| **Post Call Surveys** | Results for the selected queue. Needs permission to view post call surveys. See [Post Contact Surveys](/Post-Contact-Surveys/). |

<a id="agent-perfomance"></a>

### Agent and queue tables

In both tables, select the gear icon to hide, show or reorder columns, then select **Accept**. In **Agent Performance**, select the eye icon to show or hide offline agents.

The columns depend on **Get Metrics V2**:

- **Off**: a short list, including **Handled In**, **Handled Out**, **Callbacks**, **SMS**, **Email**, **Chat**, **AHT** (average handle time), **Holds**, **Hold Duration**, **Longest Hold**, **Missed** and **Avg ACW**.
- **On**: a longer list of Amazon Connect metrics, such as answer rate, transfers, interaction time and service levels.

With Metrics V2 on, you can also group the **Agent Performance** table and filter it by routing profile or agent hierarchy.

## Change the layout

You can move, resize, add and remove widgets, and save the result as a layout.

1. Select **Edit Layout**.
2. Drag a widget to move it. Drag its corner to resize it.
3. To add or remove widgets, select the **Manage Button** icon in the toolbar. Select **Add** or **Remove** next to a widget, then **Done**. You cannot remove the toolbar.
4. Select **Save**.
5. Enter a **Version title**. To replace a saved layout, choose its name from the list.
6. Set the **Scope**. **Private** marks the layout as yours. **Global** is for layouts you share.
7. Select **Submit**.

To use a saved layout, select **Edit Layout**, then **Select Version**, then **Apply** next to the layout. You can delete a layout from the same list. Only the owner can change or delete a **Private** layout. Other users can change or delete a **Global** one.

To go back to the original layout, select **Edit Layout**, then **Restore Default**. To leave without saving, select **Close Editor**.

## User info

The bar at the bottom of **Home** shows your routing profile, your queues and your phone settings, including **ACW Time**. If your instance uses Disaster Recovery, it also shows your Regions.

If you have the **Routing profile - self** permission, you can change your own routing profile here. See [Self-Service Routing Profile Management](/Routing-Profile-Management/).

## Permissions for Home

An administrator sets these in **Settings > Access Control > User Permissions**, under **Dashboard**. See [Permission Groups](/Permission-Groups/).

| Permission | What it controls |
|---|---|
| **Home tab** | The **Home** page |
| **Agent performance** | The **Agent Performance** table |
| **Average times** | The average times |
| **Agent Availability** | The **Agent Availability** widget |
| **Contacts** | The **Contacts** totals |
| **Contacts in Queue** | The **Contacts In Queue** widget |

A separate setting, **Agent Performance Permission**, controls whose results you see: **Own Performance**, **Performance of Agents in My Queues** or **All Performance**.
