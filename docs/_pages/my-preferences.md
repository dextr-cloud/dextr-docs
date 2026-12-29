---
title: "My Preferences"
permalink: /my-preferences/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use **My Preferences** to set your language, phone, ringtones and audio devices. The settings apply only to you. You need no special permission.

## Open My Preferences

1. Select your name at the bottom of the side navigation.
2. Select **User preferences**.

Most settings save as soon as you change them. For the others, select the pencil icon, make the change and select **Save**.

## Phone

| Setting | What it does |
|---|---|
| **Default Country** | The country code used when you dial. If you do not set it, ConnectPath uses the default for your instance. |
| **Type** | **Soft Phone** takes calls in the browser. **Desk Phone** sends calls to a phone. |
| **Number** | The number of your desk phone. Shown only when **Type** is **Desk Phone**. |

## Check your microphone and speakers

Under **Preferences**, use **Audio Devices** to choose and test your devices:

1. Choose your **Microphone** and **Speaker**.
2. Play the test sound to check the speaker, and adjust **TEST VOLUME** if you need to.
3. Under **TEST MICROPHONE**, select **Let's Check** and speak. The signal moves if the microphone works.
4. Select **Stop**.

If a device is missing, check that it is plugged in and that the browser can use your microphone. See [Allow your microphone](/login/#allow-your-microphone).

## Preferences

| Setting | What it does |
|---|---|
| **Jabra Generation** | The generation of your Jabra headset, **Gen 2** or **Gen 3**. |
| **Recent activity period** | How far back your recent activity goes: the last **24 hrs**, or since midnight (**12AM ->**). |
| **Favorite Tab** | The page that opens after you sign in. The list shows only pages you can use. |
| **Default Contact Tab** | The tab that opens in the [contact panel](/contact-panel/) when you accept a contact. If your administrator has set one for the instance, that one is used instead. |
| **Dark Mode** | Switches between the light and dark theme. |
| **System language** | English, Spanish, Portuguese, French, Afrikaans or Simplified Chinese. Close and reopen ConnectPath to change the language everywhere. |

## User info

Your **Username** cannot be changed here. You can edit **First Name**, **Last Name** and **Email**, unless your organization uses single sign-on (SAML). In that case, ask your administrator.

**E911 Address** is your address for emergency calls. It appears only when your **Default Country** is the United States. Select the pencil icon, fill in the address and select **Save Address**. Update it if you move.

## Ringers and sounds

Set these under **SOUNDS**.

| Ringer | When it plays |
|---|---|
| **Voice Call** | Calls, callbacks, chats and video calls from Amazon Connect |
| **Task** | Tasks, emails and SMS |
| **Peer Call** | Calls from another agent |
| **New Chat Message** | A new message in a conversation |
| **Call Ended** | A call ends |

**Voice Call**, **Task** and **Peer Call** each have a **Primary** and a **Secondary** ringer. Turn on **Secondary** to ring a second device too, such as your computer speakers when you wear a headset.

To change a ringer:

1. Choose a sound. Play it to hear it, then select **Save**.
2. Choose the **Output Device**, then select **Save**.
3. Set the **Volume**.
4. For a primary ringer, refresh the page or sign in again for the change to take effect.

Things to know:

- **Output Device** and **Volume** for the primary **Voice Call** and **Task** ringers appear only when **Enable Voice call Monitoring** is on in [Instance Details](/instance-details/).
- The secondary ringer does not play if it uses the same output device as the primary.
- "Device not found revert to default." means that the device you chose is not connected.

For more about alerts, see [Incoming Contact Alerts and Ringtones](/notification/).

## Other settings

| Setting | What it does |
|---|---|
| **Skip Go To Application** | When on, you go straight into ConnectPath after you sign in. See [Login](/login/). |
| **Self Assign Quick Connect** | The quick connect used when you create a task and assign it to yourself. Select the refresh icon to look it up again. |
