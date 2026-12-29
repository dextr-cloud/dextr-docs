---
title: "Engage: SMS"
permalink: /engage-sms/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Send and answer text messages in the **Tasks** tab of **Customer Engagement**.

## Before you start

- An administrator must connect an SMS number first. See [Outbound SMS](/outbound-sms/).
- To start a conversation yourself, **Outbound messages** must be on in [Instance Details](/instance-details/).

## Answer a text message

1. When a message arrives, select **Accept**. The conversation appears in the **Tasks** list.
2. Select it, write your message and select **Send**.

A message can have up to 918 characters. The count is below the message. Select the paperclip to add files, up to 5 MB in total.

New messages from the customer come to you until you end the conversation.

## Text one person

1. In the **Tasks** tab, select the message button at the bottom of the list.
2. Keep **Single recipient** selected.
3. Search for a contact, or enter a phone number.
4. In **SMS Number**, choose the number to send from.
5. Select **Continue**. When the conversation opens, write your message and select **Send**.

If ConnectPath says that you must be in a custom or routable status, change your status and try again.

## Text up to 25 people

You can send the same message to up to 25 people at once. You need an SMS number from Twilio.

1. In the **Tasks** tab, select the message button at the bottom of the list.
2. Select **Bulk recipients**.
3. Choose the **Twilio SMS channel**.
4. Paste the phone numbers into **Recipients**. Separate them with commas, spaces, semicolons, tabs or new lines. ConnectPath removes duplicates and lists numbers that are not valid. Correct those before you send.
5. Choose a **Contact flow**, or leave it empty to use the default.
6. Write the message, select **Send** and confirm.

A table then shows the result for each number. If some failed:

- **Retry failed** sends to those numbers again.
- **Copy failed** copies the numbers.

Select **Send another batch** to start a new message, or **Done** to close the window.

## Write faster

- **Scripts**: open the suggestions box next to the message and choose a script. See [Scripts](/Configuring-Scripts/).
- **Smart Replies**: select a message in the conversation to get suggested answers. This needs the **Smart replies** permission. See [Smart Replies](/smart-replies/).
- **Translations**: turn this on at the top of the conversation to translate messages. Set your own language with **System language** in [My Preferences](/my-preferences/).

## Pause or end the conversation

Select **Pause** when you are waiting for something, and **Resume** when you are ready to continue.

To finish:

1. Select **End Conversation**.
2. If a disposition window opens, choose an outcome. See [Dispositions](/engage/#dispositions).
3. Select **Clear Task**.
