---
title: "CCP logs in your AWS account"
permalink: /ccp-logs/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

ConnectPath can send each agent's softphone logs to Amazon CloudWatch in your own AWS account. These are the logs of the Amazon Connect Contact Control Panel (CCP). They help explain missed calls, errors and call quality problems.

Without this option, an agent must [download the logs by hand](/ConnectPath-Log-Generation/) before they refresh the page or log out. With it, the logs are already saved.

The option is **off by default**.

## Before you start

- You need access to the [ConnectPath Admin portal](/admin-portal/).
- Your ConnectPath stack must be recent enough to include the log group. If the card shows a warning about this, [update the stack](/update-stack/) first.
- CloudWatch charges for the logs that are written, stored and searched. AWS bills these to your account.

## Turn CCP logs on

1. Sign in to the [Admin portal](https://go.connectpath.cx/admin/) and select the instance.
2. On the **Overview** tab, find the **CCP logs** card.
3. Select the checkbox. It shows the name of the log group.
4. Choose **Save**. The card shows **On**.
5. Ask agents to reload ConnectPath. Logs start only after a reload.

## Turn CCP logs off

Clear the checkbox and choose **Save**. Sending stops in about a minute. Agents do not need to reload. Logs that were already written stay until they expire.

## Find the logs

The log group is `/dextr-<alias>/ccp-logs`, in the same Region as your Amazon Connect instance. Logs are kept for **14 days**.

There is one log stream per agent per day. Stream names start with the date and end with a code instead of the username, such as `2026/12/01/0123456789abcdef`.

Each entry is JSON:

| Field | Contains |
| --- | --- |
| `level` | Severity, such as `INFO`, `WARN` or `ERROR` |
| `component` | The part of the softphone that wrote the entry |
| `text` | The message |
| `agentResourceId` | The Amazon Connect agent ID, when known |
| `exception` | Error details, when there are any |
| `objects` | Extra details, on warnings and errors only |

To list recent errors, run this query in CloudWatch **Logs Insights**, with the log group selected:

```
fields @timestamp, text, exception.message, agentResourceId
| filter level = "ERROR"
| sort @timestamp desc
```

## What is masked

Masking is always on. It is applied in the agent's browser before anything is sent, and again before the log is written.

| Found in the log | Written as |
| --- | --- |
| Email addresses | `[email]` |
| Phone numbers | `[phone]` |
| Other numbers of 9 or more digits | `[number]` |

Agent and contact IDs are kept, so that you can match an entry to a contact.

Masking works by pattern. A number written in an unusual way may not be recognized, and other text, such as a name, is not masked. Limit who can read the log group.

## If no logs appear

1. Check that the **CCP logs** card shows **On**.
2. Ask the agent to reload ConnectPath, then take a call.
3. In the Admin portal, open the **Upgrade/Install** tab. If **Update Stack** is shown, run it.
4. Check that you are in the right AWS account and Region.

If there are still no logs, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
