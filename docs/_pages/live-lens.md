---
title: "Live Lens"
permalink: /live-lens/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Live Lens shows the live transcript of a call, with sentiment, and an AI summary of the call. It appears next to the contact in **Engage**. The data comes from Amazon Connect Contact Lens.

Live Lens works for voice calls and queued callbacks. It does not appear for chats, tasks or email.

## Before you start

**In AWS**

- Contact Lens is turned on for your Amazon Connect instance. In the AWS console, open the instance and go to **Analytics tools**.
- Your contact flows have a **Set recording and analytics behavior** block that:
  - records both the agent and the customer
  - uses **real-time** analytics. Post-call analytics alone does not give a live transcript.
  - has the generative AI post-contact summary turned on, if you want AI summaries
- If you transfer calls to another queue or agent through a different flow, that flow needs the block too.

For the steps, see [Enable conversational analytics](https://docs.aws.amazon.com/connect/latest/adminguide/enable-analytics.html) in the AWS documentation. AWS charges for Contact Lens.

**In ConnectPath**

- Your ConnectPath stack includes Live Lens. If it does not, [update the stack](/update-stack/).
- You have the **Integration** permission with **View** and **Edit**.

## Turn on Live Lens

1. Go to **Settings > Addons > Integrations / Extensions**.
2. In the **CORE** section, find the **Live Lens** card.
3. Choose **CONNECT**. When it is on, the button shows **CONNECTED**.

If you see an error code, see [Error codes](#error-codes).

The card also has a switch between **Live data allowed** and **Demo only**. It controls SwarmControl, not the Live Lens panel. See [SwarmControl](/swarmcontrol/).

## Give users permission

Go to **Settings > Access Control > User Permissions**, edit the permission group and open **Quality/Analytics**.

| Permission | Shows |
| --- | --- |
| **Transcripts** | The **Transcript** tab |
| **Analytics** | The **AI Summary** tab |

A user with neither permission does not see the panel.

## Use Live Lens on a call

1. Accept or place a call in **Engage**. The **Contact Lens** panel appears with the contact details.
2. Open the **Transcript** tab to follow the conversation. Lines have a sentiment label: **Positive**, **Neutral**, **Mixed** or **Negative**.
3. Scroll up to read earlier lines. Scroll back to the bottom to follow the conversation again.
4. After the call, open the **AI Summary** tab. The summary updates during after contact work and shows **Ready** when it is complete.

The panel closes a short time after the call ends.

If the transcript looks incomplete, choose **Re-sync transcript** (the circular arrows) at the bottom of the panel.

## Status messages

| Message | What it means |
| --- | --- |
| **Connected — waiting for the first transcript line…** | Live Lens is working. Nobody has spoken yet, or Contact Lens has not sent a line. |
| **Transcript paused — catching up…** | Lines are late. Wait, or choose **Re-sync transcript**. |
| **AI summary pending from Contact Lens** | There is no summary yet. |
| **Real-time analytics unavailable for this contact** | The contact flow does not use real-time analytics. Check the **Set recording and analytics behavior** block. |
| **Contact Lens is disabled** | Turn on Contact Lens for the Amazon Connect instance. |
| **You don't have permission to view this content** | Ask an administrator for the **Transcripts** or **Analytics** permission. |
| **Live Lens connection failed** | Check your network connection. If it continues, contact support. |

## Error codes

These can appear when you turn on Live Lens.

| Code | Cause | What to do |
| --- | --- | --- |
| **LL0001** | Live Lens is disabled for this instance. | Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com). |
| **LL0002** | A sign-in setting is missing on the instance. | Contact ConnectPath support. |
| **LL0003** | Your stack does not include Live Lens. | [Update the stack](/update-stack/), then turn on Live Lens. |
| **LL0004** | Contact Lens is not turned on in Amazon Connect. | Turn on Contact Lens, then turn on Live Lens. |

## Turn off Live Lens

1. On the **Live Lens** card, choose **CONNECTED**.
2. Choose **Disable**.

This also stops live data in SwarmControl. People who use live data there see simulated data instead.
