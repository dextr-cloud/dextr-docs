---
title: "Active Contacts Registry"
permalink: /active-contacts-registry/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

The **Active Contacts Registry** lists the contacts that are in progress in your Amazon Connect instance: waiting in a queue or connected to an agent. Supervisors can use it to transfer, monitor or stop a contact.

## Before you start

The permission is off unless an administrator grants it. Go to **Settings > Access Control > User Permissions**, edit the permission group and open **Users and Permissions**. Under **Active Contacts Registry(ACR)**, turn on:

| Permission | Allows |
| --- | --- |
| **View** | Open the page |
| **Remove** | Stop contacts and purge old entries |

## Open the registry

Choose **Active Contacts Registry** in the sidebar. Each row shows the contact ID, channel, initiation method, queue, the time it entered the queue, the agent, and the time it connected.

Use the refresh button to load the latest list. A dot on the button means that there is newer data.

To act on a contact, select its row. The available actions appear above the table.

## Transfer a contact

1. Select the contact.
2. Choose **Transfer Contact**.
3. Choose the destination and confirm.

- You can transfer any task or email. For these, the destination must be an agent or a queue.
- You can transfer a call or chat only if it is assigned to you.
- You cannot transfer a contact that you are monitoring, or one that was already transferred.

If you see **Missing contact flow selection in settings.**, an administrator must choose the outbound messages contact flow in [Instance Details](/instance-details/).

## Monitor a contact

1. Select a call or chat that is not your own.
2. Choose **Monitor this contact**. It opens in **Engage**.

You need Amazon Connect monitoring permissions. See [Monitor and Barge In on Contacts](/Enabling-Silent-Monitoring/).

## Stop a contact

**This ends the contact for the customer and the agent. You cannot undo it.**

1. Select the contact.
2. Choose **Stop Contact**.
3. Choose **Stop** to confirm.

If you are monitoring the contact, this ends only your monitoring. You cannot stop a call that was transferred.

## Purge old entries

An entry can stay in the list after its contact has ended. To clean up, choose **Manually Purge Inactive Contacts** (the trash icon) and confirm.

This removes every entry that has had no update for 8 hours, not only the one you selected. You cannot undo it. It does not end contacts in Amazon Connect, so a long-running task can disappear from the list while it is still active.
