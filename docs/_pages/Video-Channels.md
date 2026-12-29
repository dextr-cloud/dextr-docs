---
title: "Video Calls"
permalink: /Video-Channels/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Agents can have video calls with customers on the **Video** tab of the **Engage** page. There are two ways to offer video:

| | Amazon Connect video | Video through Amazon Chime |
| --- | --- | --- |
| How it starts | The customer starts a call from your website or app, and it arrives like any other call | The agent creates a meeting and sends the customer a link |
| Setup in ConnectPath | None | Install a card and give agents permission |
| Setup in AWS | Set up in-app, web, and video calling in Amazon Connect | None. The card creates what it needs. |

## Amazon Connect video

Set up [in-app, web, and video calling](https://docs.aws.amazon.com/connect/latest/adminguide/inapp-calling.html) in Amazon Connect.

When a call can carry video, the agent sees *"This call has video capabilities. To join the meeting click here."* The video opens on the **Video** tab. The Amazon Chime card and the **Video** permission are not needed.

## Video through Amazon Chime

### Before you start

- You need permission to edit integrations.
- The card creates resources in your AWS account, including a CloudFront distribution and an S3 bucket for the customer's meeting page. AWS charges you for them and for Amazon Chime usage.
- Your network must allow the Amazon Chime hosts in [System Requirements](/system-requirements/#amazon-chime).

### Install the card

1. Sign in to the [ConnectPath Admin portal](/admin-portal/) and open your instance.
2. Open the **Upgrade/Install** tab.
3. Under **Integrations**, find **Video Calling via Amazon Chime** and install it.
4. Wait for the installation to finish.

If you don't see the Integrations section there, choose **Deploy** on the card in ConnectPath (Settings > Addons > Integrations / Extensions).

### Give agents permission

1. In ConnectPath, go to **Settings > Access Control > User Permissions** and edit the agents' permission group.
2. Under **Channel**, turn on **Video**.
3. Save.

### Start a video call

1. On the **Engage** page, open the **Video** tab.
2. Choose **Create Meeting**. The meeting starts, with your audio and video connected.
3. Copy the link next to **Meeting Info**.
4. Send the link to the customer by email or SMS. To start a new SMS or email from ConnectPath, **Outbound messages** must be set up in **Instance Details**. See [Engage: SMS](/engage-sms/) and [Engage: Email](/engage-email/).

Use the controls next to the video to mute, turn the camera on or off, share your screen, choose devices, or end the meeting.

### What the customer does

1. Open the link. It opens in the customer's browser, on a computer or a phone.
2. Choose **Join Meeting**.
3. Allow the browser to use the microphone and camera.

The customer can change audio and video settings, or leave the meeting, from the same page.
