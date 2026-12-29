---
title: "Engage: Phone"
permalink: /engage-phone/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use the **Phone** tab in **Customer Engagement** to make and handle calls.

## Before you start

- Set your phone type and default country in [My Preferences](/my-preferences/#phone).
- If you use a soft phone, [allow your microphone](/login/#allow-your-microphone).

## Make a call

1. Open **Customer Engagement** and select **Phone**.
2. If you see a queue list, choose the queue to call from. This sets the caller ID that the customer sees.
3. Check the country flag, then enter the number. You can type it or use the **Dial Pad**.
4. Select **Send**.

Other ways to call:

- Select the contact icon next to **Send** to search your directory and quick connects.
- Select **Redial** to call the last number you dialed.
- Use quick dial in the [header](/home/#header) from any page.

The queue list appears only if **Multiple Outbound Queues** is on in [Instance Details](/instance-details/) and you have the **Change Outbound Queue** permission.

## Call controls

| Control | What it does |
|---|---|
| **Hold** / **Resume** | Puts the customer on hold, or brings them back. In a conference, this becomes **Hold All** / **Resume All**. |
| **Mute** / **Unmute** | Turns your microphone off or on. |
| **Keypad** | Sends tones, for example to use a phone menu. Select **Go Back** to return to the controls. |
| **Add** | Calls another person and adds them to the call. |
| **Transfer** | Passes the call to someone else. |
| **Recording Control** | Stops or starts recording. Needs the **Toggle Recording** permission. |
| **End Call** | Ends the call for you. |

## Transfer a call

1. Select **Transfer**.
2. Search for an agent, a queue or a phone number, and select it. You can also enter a new phone number.
3. Select **Warm** or **Blind**.

| Type | What happens | Where it can go |
|---|---|---|
| **Warm** | You talk to the other person first while the customer waits. | Agents, queues and phone numbers |
| **Blind** | The call moves straight away and you leave it. | Queues and phone numbers |

**Blind** is not available when you choose an agent. Use **Warm**, or transfer to a queue.

To finish a warm transfer, tell the other person about the call. Then select **End Call** to leave the customer with them, or select **Join** to talk together first.

If an agent or queue is missing from the search, ask your administrator to check the quick connects in Amazon Connect.

## Hold a conference call

1. Select **Add**.
2. Choose or enter who to call, then select **Call**.
3. When they answer, select **Join** to bring everyone together.

Use the controls next to each person to put them on hold or remove them. If multi-party calling is on in your Amazon Connect instance, you can also mute them. With multi-party calling, up to six people can be on a call, including you. Without it, the limit is three.

## After the call

1. If a disposition window opens, choose an outcome. See [Dispositions](/engage/#dispositions).
2. Finish your notes in the [contact panel](/contact-panel/).
3. Select **Clear Contact** to end after contact work (ACW).

Your ACW time limit is shown as **ACW Time** in the bar at the bottom of [Home](/home/#user-info).

## Related pages

- [Live Lens](/live-lens/): transcript and AI summary for a call
- [Silent Monitoring and Barge-In](/Enabling-Silent-Monitoring/): for supervisors
- [Block callers](/block-callers/)
