---
title: "Dispositions"
permalink: /dispositions/
redirect_from:
  - /mld/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

A disposition records the outcome of a contact. Agents choose it when the contact ends. Go to **Settings** > **Setup** > **Dispositions**.

## Before you start

You need **General**: View to open the page and **General**: Edit to change it. See [Permission Groups](/Permission-Groups/).

## Turn on dispositions

1. Turn on **Enable Call Dispositions**.
2. Set **Mode** to one of the two options.

| Mode | Use it when |
| --- | --- |
| **Single Level** | Agents choose one outcome from a list. |
| **Multi Level** | Agents choose an outcome in steps, for example Sales, then Cancel, then Price. |

Only one mode is active at a time.

## Set up single level dispositions

1. Open the **Single Level** tab.
2. Choose **Add Call Disposition**.
3. Enter a **Name** of 3 to 40 characters.
4. Choose at least one queue in **Queues**.
5. Choose the **Channels**: Chat, Voice, Email, Sms or Task. Leave it blank to use the disposition on all channels.
6. Save it.

Turn on **Allow Custom Input** to let agents type their own outcome. This option works only in single level mode.

If no disposition matches the contact's queue and channel, and **Allow Custom Input** is off, the disposition window does not stay open.

## Set up multi level dispositions

A series is a group of dispositions for one or more queues. Each series has up to three levels that agents choose from.

### Add a series

1. Open the **Multi Level** tab.
2. Choose **Add new series**.
3. Enter a **Name** of 3 to 40 characters.
4. Choose the **Queues**. A queue can belong to only one series, so queues that are already used are not listed.
5. Choose the **Channels**, or leave it blank for all channels.
6. Save the series.

The series itself is **Level 0**. Agents do not choose it.

### Add the levels

1. Tick the series.
2. Choose **Add new sub series**. This adds an item to **Level 1**.
3. Enter the **CTR Value** and the **Item Name**, each 3 to 40 characters, then save.
4. Tick the Level 1 item and repeat to add **Level 2** items. Do the same for **Level 3**.

| Field | What it is |
| --- | --- |
| **Item Name** | The text agents see in the list. Lists are in alphabetical order. |
| **CTR Name** | The attribute that holds the answer. This is fixed: `Disposition` for Level 1, `Disposition_LVL_2` for Level 2 and `Disposition_LVL_3` for Level 3. |
| **CTR Value** | The value saved to the contact record in Amazon Connect. Use this value in your reports. |

## Make dispositions mandatory

Turn on **Mandatory dispositions**. Single level and multi level each have their own switch.

Mandatory dispositions work only for agents whose After Call Work (ACW) time is 0:

| ACW time | What happens |
| --- | --- |
| 0 | The window stays open until the agent saves a disposition. |
| More than 0 | The timer is shown, and the window closes when it ends, even if nothing was saved. |

Set the ACW time for each person in [Users](/users/#field-reference).

In multi level mode, only Level 1 is required.

## What agents see

When a contact ends, the disposition window opens. In multi level mode it shows **Level 1**, **Level 2** and **Level 3**, and each choice sets the options in the next list. The agent chooses the outcome and selects **Save**.

Callbacks use the dispositions for the Voice channel.

To change a disposition later, open the contact in [Activity](/activity/) and choose **Edit Disposition**.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Agents don't get any dispositions | **Enable Call Dispositions** is on, and at least one disposition or series includes the contact's queue and channel. |
| The window closes before the agent chooses | The agent's ACW time is more than 0. Set it to 0 to make dispositions mandatory. |
| A multi level window closes with an error | The queue has no series, or the series has no Level 1 items. |
| A queue is missing when you add a series | Another series already uses it. |
