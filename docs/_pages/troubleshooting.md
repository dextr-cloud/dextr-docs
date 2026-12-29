---
title: "Troubleshooting"
permalink: /troubleshooting/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Find your problem below. If the steps do not fix it, [collect the details](#before-you-contact-support) and contact support.

## Sign-in

**For everyone**

- **Allow pop-ups** for `https://go.connectpath.cx`. Amazon Connect sign-in opens in a pop-up. If it is blocked, you see *"Sign-in didn't complete. Check your instance alias, make sure pop-ups are allowed, and try again."*
- **Check the instance alias.** Enter only the alias, not the full web address.
- **Check that you can sign in to Amazon Connect directly.** If you cannot, the problem is with your Amazon Connect user or your identity provider.
- If you see **An agent has already been initialized**, ConnectPath is already open. Close the other tabs, then reload the page.

**For administrators**

- `https://go.connectpath.cx` must be an approved origin on your Amazon Connect instance.
- The user must exist in both Amazon Connect and ConnectPath.
- If you use SAML, the sign-in address set during onboarding must be correct. If it changed, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
- For problems with the Admin portal, see [ConnectPath Admin portal](/admin-portal/).

## The softphone stops getting updates

You see *"ConnectPath stopped receiving updates from Amazon Connect. Your status may be out of date and you could miss calls."*

1. Choose **Reload** in the message.
2. Check that your status is correct.
3. If it happens again, check that ConnectPath and the Amazon Connect softphone are not open in another tab.

## Chrome suspends the tab

Chrome can suspend tabs that you are not using. This can disconnect ConnectPath if you do not get many contacts. To keep it active:

1. In Chrome, go to **Settings > Performance**.
2. Under **Always keep these sites active**, add `go.connectpath.cx`.

## You cannot answer calls, or have no sound

- Check that Chrome is allowed to use the microphone, and that the right devices are selected in [My Preferences](/my-preferences/).
- Another application may be holding your headset. See [Turning Off Exclusive Control of Audio Devices](/Turning-Off-Exclusive-Control-of-Audio-Devices/).
- Run the Amazon Connect endpoint test and see [Endpoint Test Troubleshooting](/endpoint-test-troubleshooting/).
- Try the same call in the Amazon Connect softphone. If it fails there too, the cause is outside ConnectPath.

## Outbound calls fail

- Outbound calls must be turned on for your Amazon Connect instance.
- The agent's outbound queue needs an outbound caller ID number.
- Check the outbound whisper flow for errors.

## Transfers fail

- The quick connect must exist in Amazon Connect and be assigned to the queue.
- The agent's routing profile must include that queue.

## A button or page is missing

Most missing features are a permission. An administrator can check the user's permission group under **Settings > Access Control > User Permissions**.

| Problem | Permission |
| --- | --- |
| You cannot raise your hand | **Raise Hand**, under **Communication and Presence** |
| Recordings do not show | **Recordings**, under **Quality/Analytics** |
| SwarmControl does not show | **SwarmControl access**, under **Communication and Presence** |

For the full list, see [Permission Groups](/Permission-Groups/).

## Reports do not work

- Check that the user has a reporting permission.
- Check **Reporting Bucket** under **Settings > Setup > Instance Details**.
- If you use your own S3 bucket, ConnectPath must have write access to it. If you see *"Provided S3 bucket doesn't have write permissions, please provide write access"*, correct the bucket policy.

## Queue and contact data does not update

Go to **Settings > Addons > Integrations / Extensions** and find the **Amazon Connect Event Streams** card. Make a test call. **CTR**, **Agent**, and **Contact** should each show a recent event within one minute. If they do not, check data streaming on your Amazon Connect instance, or see [Use an Existing Kinesis Stream](/kinesis/).

## You cannot create a user

- The username must not already exist.
- All required fields must be filled in.

## Before you contact support

Open a support ticket from ConnectPath. For the steps, see [Support](/support/).

Include as many of these as you can:

- Your instance alias
- The names of the affected agents, and where they work (office, home, or VPN)
- The date, time, and time zone of the problem
- The contact ID, and the type of contact: voice, chat, SMS, or email, inbound or outbound, and whether it was transferred
- What you did, what you expected, and what happened
- For audio problems, what you heard: no sound, one-way sound, echo, or choppy sound
- Who is affected: one agent, one site, or everyone
- Whether the same thing happens in the Amazon Connect softphone
- The results of the endpoint test
- The call logs. See [ConnectPath Log Generation](/ConnectPath-Log-Generation/).
