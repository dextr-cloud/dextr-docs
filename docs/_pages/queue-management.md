---
title: "Queues"
permalink: /queue-management/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use **Queues** to see your queues and the agents who serve them, and to move agents between queues when demand changes. Changes are made to Amazon Connect routing profiles.

## Before you start

| To do this | You need |
| --- | --- |
| Open **Queues** and see queues and agents | The **General** permission, **View** |
| Save or restore a version, see changes, manage skills, or move and copy agents | The **General** permission, **Edit** |

Permissions are set under **Settings > Access Control > User Permissions**. See [Permission Groups](/Permission-Groups/).

Two steps are recommended before you move anyone. Neither is required.

- **Save a version**, so that you can undo your changes.
- **Set up skills**, so that you can find suitable agents faster.

## Save a version

A version is a snapshot of your current agents, routing profiles, and queues.

1. In the left navigation, open **Queues**.
2. Choose **Save Version**.
3. Enter a **Version title** and save.

ConnectPath shows a reminder when you have no saved version. Choose **Don't show me this again** to turn it off.

## Restore a version

1. Choose **Restore Version**. The **Saved versions** list opens, with the date and time and the person who saved each version.
2. Find the version and choose the restore icon.

The restore runs in the background and can take a few minutes. You get an email when it finishes. Only one restore can run at a time.

To remove a version that you no longer need, choose the trash icon.

## Set up skills

A skill is a label that you give to agents and queues. ConnectPath uses skills only to filter lists on this page. They do not change how Amazon Connect routes contacts.

Each skill has a level of one to three stars. On a queue, the level shows how much of the skill is needed. On an agent, it shows how well the agent has it.

1. Open the actions menu and choose **Manage Skills**. Add the skills that you need.
2. Select one or more queues, open the actions menu, and choose **Assign Skills**. Choose the skills and a level for each.
3. Use the menu at the top left to change from **Queues** to **Agents**.
4. Select one or more agents and assign skills in the same way.

## Move or copy agents to a queue

1. In the **Queues** view, find the queue. You can search by name or add filters.
2. Expand the queue. The agents already on the queue are on the right. Other agents are on the left, with their routing profile, status, skills, and metrics.
3. To move agents, choose a routing profile in **Target routing profile**.
4. Select one or more agents on the left and drag them to the right.
5. Drop them on **Move** or **Copy**.

| Action | What happens |
| --- | --- |
| **Move** | The agent is assigned to the routing profile in **Target routing profile**. The agent no longer uses the previous routing profile. |
| **Copy** | The agent keeps the current queues and gets this one too. ConnectPath creates a routing profile named `<current profile>:::<queue>`, or uses it if it already exists, and assigns the agent to it. The queue is added for voice, chat, and tasks. |

Larger changes run in the background. You see a message, and get an email when they finish. Wait for one change to finish before you start another of the same kind.

### Routing profile limit

Copy can create new routing profiles, and AWS limits how many an instance can have. ConnectPath stops copying when you get within 10 of the limit. If you see *"This instance has reached the ConnectPath limit of 90 routing profiles."*, delete routing profiles that you no longer use in Amazon Connect, or use **Move** instead.

## See what changed

Choose **Trail Changes** to see agents who were moved or copied, and where they went. Choose **7 Days** or **30 Days**, or set a **Date range**.
