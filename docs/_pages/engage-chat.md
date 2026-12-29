---
title: "Engage: Chat"
permalink: /engage-chat/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use the **Chat** tab in **Customer Engagement** to answer customers who start a chat. You can handle more than one chat at a time if your Amazon Connect routing profile allows it.

## Answer a chat

1. Set your status to **Available**.
2. When a chat arrives, select **Accept**.
3. Select the chat in the list, write your message and select **Send**.

You can format text and add lists, links and emoji. Select the paperclip to attach a file, or paste an image of up to 10 MB.

The list shows the last message in each chat. A number marks chats with unread messages. An administrator chooses the order with **Sort Chat Conversations By** in [Instance Details](/instance-details/):

| Option | Order |
|---|---|
| **Creation Time** | Oldest chat first |
| **Idle Time** | Sorted by time since the last activity |
| **Customer Awaiting Response** | The customer who has waited longest first |

## Use ready-made answers

- **Scripts**: use the suggestions box above the message to search for a script, then select it. If the script needs a detail that ConnectPath does not have, it asks you to fill it in. See [Scripts](/Configuring-Scripts/).
- **Quick Responses**: if Amazon Connect quick responses are set up for your instance, they appear in the same box.
- **Smart Replies**: select a message in the chat to get suggested answers. This needs the **Smart replies** permission. See [Smart Replies](/smart-replies/).

Check the text before you select **Send**.

## Translate a chat

1. Turn on **Translations** at the top of the chat.
2. Check **Customer language**, and change it if it is wrong.
3. Write in your own language. ConnectPath translates the message for the customer.

Set your own language with **System language** in [My Preferences](/my-preferences/).

## Transfer a chat

1. In the chat list, select the transfer icon (**Transfer chat**).
2. Search for an agent or a queue, and select it.
3. Select **Transfer**.

## End a chat

1. Select **End Conversation** and confirm.
2. If a disposition window opens, choose an outcome. See [Dispositions](/engage/#dispositions).
3. Finish your notes, then select **Clear Task**.
