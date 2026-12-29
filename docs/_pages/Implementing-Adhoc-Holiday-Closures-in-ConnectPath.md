---
title: "Adhoc / Holiday Closures"
permalink: /Implementing-Adhoc-Holiday-Closures-in-ConnectPath/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Closure events close one or more queues for a holiday, a meeting or an emergency. You add a check to your contact flow once. After that, you manage closures in ConnectPath and don't need to change the flow.

## Before you start

You need:

- The **Hours of operations** permission: View, Create, Edit or Remove. See [Permission Groups](/Permission-Groups/).
- **Timezone** set in [Instance Details](/instance-details/#account). All closure times use this time zone. You cannot create an event until it is set.
- Access to edit and publish contact flows in Amazon Connect.

## Step 1: Add the check to your contact flow

Do this in each contact flow that sends contacts to a queue you want to close.

1. Add a **Set working queue** block and choose the queue. This must come before the check, because the check uses the contact's queue.
2. Add an **Invoke AWS Lambda function** block. Choose the ConnectPath function named `dextr-<alias>-schedule`, where `<alias>` is your Amazon Connect instance alias.
3. Add a **Check contact attributes** block. Set the namespace to **External** and the key to `isClosed`. Add two conditions: equals `true` and equals `false`.
4. From `true`, add a **Play prompt** block. Set the text dynamically, with the namespace **External** and the key `tts`. This reads the message from the closure event.
5. After the prompt, disconnect the contact. You can transfer it or send it to another flow instead.
6. From `false` and **No Match**, continue with your normal routing. Do the same for the **Error** branch of the Lambda block, so that contacts are still served if the check fails.
7. Save and publish the flow.

The function returns these values:

| Key | Value |
| --- | --- |
| `isClosed` | `true` when a closure event is active for the queue, otherwise `false` |
| `Reason` | The name of the active closure event |
| `tts` | The **Text to Speech** message of the event, if it has one |

If an event has no message, the prompt has nothing to read. Connect the **Error** branch of the prompt block to the next step, or play a fixed prompt.

## Step 2: Create a closure event

1. Go to **Settings** > **Configuration** > **Adhoc / Holiday Closures**.
2. Choose **New Closure Event**.
3. Enter a name. Each event needs a different name.
4. Choose the queues, or choose all of them.
5. For a closure that lasts more than one day, turn on **Multiple days**.
6. Choose the date. For a multi-day event, choose the start and end dates.
7. Leave **All Day** on to close for the full day. To close for part of the day, turn it off and enter the start and end times.
8. Enter a **Text to Speech** message if you want callers to hear one.
9. Choose **Save**.

## Manage closure events

The page lists events in three groups: **In Progress**, **Upcoming** and **Ended**. Each event shows its name, dates, number of queues and whether it has a text to speech message.

To find an event, type at least three characters of its name or of a queue name. You can edit or delete an event from the list.

To reopen a queue early, delete the event.

## Check whether a queue is open

People who can see the [Home](/home/) page don't need the closures permission to check a queue. Open the queue performance table and look at the **Open** column.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| The queue does not close | The flow is published, the queue is set before the Lambda block, and the event includes that queue. |
| The queue closes at the wrong time | **Timezone** in Instance Details. |
| Callers hear no message | The event has a **Text to Speech** message, and the prompt uses **External** and `tts`. |
| The function is not in the list | The function is added to your Amazon Connect instance under **Flows** > **AWS Lambda** in the AWS console. |
