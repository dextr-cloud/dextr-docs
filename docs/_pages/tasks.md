---
title: "Tasks"
permalink: /tasks/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Tasks are work items in Amazon Connect, such as a follow-up call or a form to process. They are routed to agents in the same way as calls and chats. In ConnectPath, you handle them on the **Tasks** tab in **Engage**.

## Before you start

- Your routing profile must include the task channel. It also sets how many tasks you can have at the same time.
- You need a quick connect to send a task to. An administrator creates these in Amazon Connect.
- Task templates are optional. An administrator creates them in Amazon Connect.

## Create a task

1. In **Engage**, open the **Tasks** tab.
2. Choose the round briefcase button at the bottom of the list.
3. If you are asked to **Select task template**, choose a template, or **Default** for a simple task. Then choose **Next**.
4. Fill in the form.
5. Choose **Create**.

A simple task has these fields:

| Field | Notes |
| --- | --- |
| **Task name** | Required. |
| **Description** | Details for the person who gets the task. |
| **References** | Links that help with the task. Choose **Add new reference**, then enter a **Reference Name** and **Reference Link**. |
| **Scheduled Date** and **Scheduled Time** | Fill in both to start the task later, or leave both empty. The time must be in the future. |
| **Assign To** | Required. Search for the destination. |

A template has its own fields. The required ones are marked. A template can also have a checkbox that assigns the task to you. To use it, first choose your self-assign quick connect in [My Preferences](/my-preferences/).

## Work on a task

Accept the task as you would any other contact. Then use these buttons:

| Button | What it does |
| --- | --- |
| **Link Case** | Links the task to an Amazon Connect case. See [Cases](/contact-panel/#cases). |
| **Pause** and **Resume** | Sets the task aside and continues it later. |
| **End Task** | Ends the task, after you confirm. |
| **Clear Task** | Removes an ended task from your list. |

In the list, a task shows **(Paused)** or **(Ended)** when that applies.

You can select a phone number or email address in the task to call, send an SMS or write an email.

If the task came from a template, you can change its fields and choose **Save**.

## Transfer a task

1. In the list, choose the arrows icon (**Transfer Task**) on the task.
2. Choose the destination.
3. Choose **Transfer**.

## Hide task attributes

Tasks can have attributes that agents do not need. An administrator can hide them with **Task Attributes Filter** in [Instance Details](/instance-details/).

## If something goes wrong

| Problem | What to do |
| --- | --- |
| You have too many active contacts | You reached the limit in your routing profile. End or transfer a task first. |
| The destination is not in **Assign To** | It needs a quick connect in Amazon Connect that accepts tasks. Ask your administrator. |
| A new task never arrives | Check the scheduled time, the flow in the quick connect, and that an agent for that queue is available. |
