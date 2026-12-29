---
title: "Monitor and Barge In on Contacts"
permalink: /Enabling-Silent-Monitoring/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Supervisors can listen to a live contact and join it when needed. There are two ways to do this:

| | Amazon Connect monitoring | ConnectPath monitoring |
| --- | --- | --- |
| Menu options | **Silent Monitor**, or **Silent Monitor/Barge** | **Silent Monitor** and **Whisper Coach** |
| Contacts | Voice and chat | Voice only |
| Join the conversation | Yes, with **Barge** | No. **Whisper Coach** lets you talk to the agent. The customer cannot hear you. |
| Turned on in | Amazon Connect | ConnectPath **Instance Details** |

You can use both. If a supervisor has Amazon Connect monitoring permission, the **Silent Monitor** option uses Amazon Connect.

## Give supervisors permission

Every supervisor needs this, for both kinds of monitoring.

1. Go to **Settings > Access Control > User Permissions** and edit the supervisor's permission group.
2. Under **Communication and Presence**, turn on **Silent Monitor**.
3. Save.

## Set up Amazon Connect monitoring

1. In the AWS console, open Amazon Connect and select your instance.
2. Open the telephony and chat options.
3. Select **Enable Multi-Party Calls and Enhanced Monitoring for Voice**. This also turns on multi-party calls for your agents.
4. To monitor and join chats, also select **Enable Multi-Party Chats and Enhanced Monitoring for Chat**.
5. Save.
6. In the Amazon Connect admin website, edit the supervisor's security profile and turn on:
   - **Real-time contact monitoring**, to listen.
   - **Real-time contact barge-in**, to join.
7. Ask the supervisor to sign out of ConnectPath and sign in again.

Older instances can need extra steps. See [Barge into live conversations](https://docs.aws.amazon.com/connect/latest/adminguide/monitor-barge.html) in the AWS documentation.

## Set up ConnectPath monitoring

You need the **General** permission with **Edit**.

1. Go to **Settings > Setup > Instance Details**.
2. Turn on **Enable Voice call Monitoring**.
3. Ask supervisors to sign out of ConnectPath and sign in again.

## Monitor a call

1. Open the Team Status drawer.
2. Right-click an agent who is on a call and is using ConnectPath.
3. Choose an option:
   - **Silent Monitor/Barge** or **Silent Monitor**: listen to the call.
   - **Whisper Coach**: talk to the agent only.

With Amazon Connect monitoring, the call opens on your **Engage** page and is accepted for you.

- To join the conversation, choose **Barge**. The agent and the customer can now hear you, as in a conference call.
- To go back to listening, choose **Silent Monitor**.
- To stop listening, choose **Exit**.

The agent can handle the call as usual while you are on it.

## Monitor a chat

Chats need Amazon Connect monitoring.

1. Find the chat in the Team Status drawer, or on the [Active Contacts Registry](/active-contacts-registry/) page.
2. Start monitoring. The chat opens on your **Engage** page.
3. Use the button in the chat to change between **Click To Barge** and **Click To Silent Monitor**.

You cannot monitor your own contacts, and you cannot transfer a contact that you are monitoring.

## If an option is missing

| Problem | What to check |
| --- | --- |
| No monitoring options on an agent | The agent must be on a contact and signed in to ConnectPath. Your permission group must have **Silent Monitor** turned on. |
| No **Whisper Coach** | **Enable Voice call Monitoring** must be on in **Instance Details**, and the contact must be a call. |
| **Silent Monitor** without **Barge** | Your Amazon Connect security profile needs **Real-time contact barge-in**. |
| A change has no effect | Sign out of ConnectPath and sign in again. |
