---
title: "SwarmControl"
permalink: /swarmcontrol/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

SwarmControl is the ConnectPath supervisor experience at **`/swarmcontrol`**. It brings **Amazon Connect Agentic CX Designer (ACXD) AI agents** and **human agent voice contacts** onto one grid so supervisors can watch live transcripts and coach AI conversations (whisper, nudge, override, intercept, approvals). Human contacts are **read-only** on this page. Supervisor actions apply to AI contacts only.

To connect ACXD agents you already run, see **[SwarmControl — connect your ACXD agents](/swarmcontrol-acxd-setup/)**. It includes the SwarmControl kit download.

> **Sample kit:** The [SwarmControl kit](/swarmcontrol-acxd-setup/#download) is **sample code**, not a supported installer. Review and test it in a non-production workspace first.

- - - -

## What supervisors see

Open **SwarmControl** from the left navigation. You see it unless your permission group sets **SwarmControl access** to **Off**. The page includes:

| UI area | Purpose |
| --- | --- |
| **Status dot** | Green with a pulse when connected to live data. Amber (labeled **Simulated**) when you see simulated data. Red when the source is live but the connection is offline. |
| **Simulated data** pill | Shown next to the status dot while the source is simulated, so nobody mistakes demo contacts for real ones. |
| **Tabs** | **Live**, **Done**, **Approvals**, **Escalated**. Each tab filters the contact grid by lifecycle and attention state. **Done** holds contacts that ended or were idle for 10 minutes. **Approvals** is the one place to see every contact waiting on a supervisor decision. |
| **Intercept filter** | A toggle at the right of the tab bar that narrows the active tab to contacts with **Intercept** armed. |
| **Contact cards** | Channel, status, turn count, and how recently the contact was active. Each card carries a **kind** label, **AI agent** or **Human agent**. A card with no attention flag shows no state chip, dot, or counter. |
| **Detail panel** | Live transcript (**Customer** and **AI** roles for AI contacts, Contact Lens segments for human contacts) plus supervisor controls for AI contacts. |

Every tab and counter has a tooltip (on hover and on keyboard focus) and a screen-reader label in the form "Label: count". The tab bar follows standard tab keyboard behavior: use the arrow keys, **Home**, and **End** to move between tabs.

### Attention tiers

SwarmControl flags contacts that need a supervisor, so you can scan the grid quickly:

| Tier | Triggered by | Where to find them |
| --- | --- | --- |
| **Critical** | A pending approval | **Approvals** tab |
| **Watch** | Intercept armed, or the contact was escalated | **Escalated** tab and the **Intercept** filter |

Cards show a left accent that matches their tier. Contacts without a flag stay visually quiet.

### Settings

The gear icon in the top bar opens the SwarmControl settings. They are saved in your browser, so they follow you between sessions on the same device.

| Setting | Options |
| --- | --- |
| **Source** | **Live** or **Simulated**. **Live** can be selected only when you meet the [live data requirements](#demo-and-live-data). The setting is not shown to users whose access is **Live data**, because they always see live contacts. |
| **Sort by** | **Most recent activity**, **Longest session**, **Needs attention**, or **Most turns** |
| **Grid size** | How many contact cards show at once: 8, 12, or 20 |
| **Detail panel** | Open a contact as an **Overlay** or **Inline** |

### The detail panel

Select a card to open its detail panel:

- **Header:** the contact's channel.
- **Approval banner:** appears when the AI flow is waiting on a supervisor decision, with **Approve** and **Deny** buttons.
- **Two-sided transcript:** the customer on one side and the AI on the other. For AI turns you see both the **draft** and what was **spoken**.
- **Action panel:** supervisor controls (see below).

**Transcript scrolling.** The oldest turn is at the top and the newest at the bottom. New turns stay pinned to the bottom. If you scroll up, auto-scroll pauses and a **Jump to latest** button appears. Scroll back to the bottom or click the button to resume. Scrolling is instant when your system is set to reduce motion.

### Supervisor actions (AI contacts only)

| Action | What it does |
| --- | --- |
| **Whisper** | Private, weak guidance injected into the ACXD generative step. It is not spoken verbatim. |
| **Nudge** | Strong private guidance the AI should follow. |
| **Override** | **Say next**: a one-shot line spoken on the next AI turn, then cleared. |
| **Intercept** | Hands the contact to a human on the **next customer turn** (the flow escalates). You choose where the contact goes. The button stays highlighted while Intercept is on. |
| **Approve / Deny** | Resolve an approval raised by the AI flow (the sticky gate). Each locks after one click until the server confirms. |

How the action panel behaves:

- One message box grows as you type (up to a maximum height) and is shared by Whisper, Nudge, and Override.
- **Whisper**, **Nudge**, and **Override** are disabled while the box is empty.
- Press **Cmd/Ctrl+Enter** to send a Whisper. **Enter** inserts a new line.
- Active whispers and a pending say-next line show as removable chips under the buttons.
- Actions are disabled for ended contacts. On the live source they are also disabled while the connection is offline. Actions are never queued for later.

### Intercept a contact

1. Select **Intercept**. A **Send the contact to…** list appears.
2. Choose **Connect to supervisor** to take the contact yourself, or choose a queue from the list. The list shows the queues available to you.
3. The hand-off happens when the customer speaks or writes again. To cancel before then, select **Intercept** again.

To use **Connect to supervisor**, your status must be **Available**. If it is not, you see *"Change your status to Available to accept the call."*

Only one supervisor can take a contact. If someone else already did, you see *"Another supervisor already intercepted this contact."* While a supervisor is connected, everyone else can view the contact but not act on it.

### Demo and live data

Two settings decide what a user sees:

- **The instance setting.** On the **Live Lens** card, an admin chooses **Demo only** (the default) or **Live data allowed**.
- **The user's permission group.** **SwarmControl access** is **Off**, **Demo (default)**, or **Live data**.

| SwarmControl access | Instance is Demo only | Instance is Live data allowed |
| --- | --- | --- |
| **Off** | SwarmControl is hidden | SwarmControl is hidden |
| **Demo (default)** | Simulated data | Starts on simulated data. The user can change **Source** to **Live** in the SwarmControl settings. |
| **Live data** | Simulated data | Always live contacts. The **Source** setting is hidden. |

To see live data, a user also needs:

- The **Transcripts** permission.
- **Live Lens** connected, with a realtime connection configured for your instance.

A user who does not meet these requirements sees simulated data. SwarmControl stays in their navigation.

When live data is not available to you, a short banner under the tab bar explains that live SwarmControl requires onboarding your Amazon Connect Agentic CX Designer flows.

- - - -

## Prerequisites checklist

Use this before turning on live SwarmControl or onboarding ACXD.

### ConnectPath / AWS

| Requirement | Why |
| --- | --- |
| **Live Lens** enabled for the instance | Transcript fan-out and the realtime connection that SwarmControl uses for AI and human cards |
| **SwarmControl** enabled for your ConnectPath stack | Provisions the SwarmControl API, storage, webhook secret, and Live Lens extensions. ConnectPath enables this for your account. Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) to turn it on. |
| Stack outputs **`AiSwarmApiUrl`** (no trailing slash), **`AiSwarmWebhookSecretArn`**, **`AiSwarmTableName`**, **`RealtimeWebSocketWssUrl`** | Used by ACXD webhooks, turn storage, and the supervisor connection |

### Amazon Connect

| Requirement | Why |
| --- | --- |
| **Contact Lens** enabled on the Connect instance | Real-time voice analytics for human agent cards. AI contacts use ACXD and the SwarmControl API instead. |
| **Escalation queue** for AI flows | The Connect block error and escalation branch uses it for intercept and failures |
| ACXD **workspace**, **API key**, and onboarded **applications** | Required by the SwarmControl kit (see [ACXD setup](/swarmcontrol-acxd-setup/)) |

### Permissions

| Permission | Section | Needed for |
| --- | --- | --- |
| **SwarmControl access** | **Communication and Presence** | Opening the page. **Demo (default)** or **Live data** allows supervisor actions on live AI contacts. |
| **Transcripts** | **Quality/Analytics** | Live data, for both AI and human contacts |
| **Silent Monitor** | **Communication and Presence** | **Human agent** contact cards on live data |

Set these under **Settings > Access Control > User Permissions**. See [Permission Groups](/Permission-Groups/).

- - - -

## Allow live data (admins)

You need permission to edit integrations and permission groups.

1. Contact ConnectPath support to enable SwarmControl for your stack and instance.
2. Go to **Settings > Addons > Integrations / Extensions** and find the **[Live Lens](/live-lens/)** card. If it is not connected, choose **Connect**.
3. On the same card, turn the SwarmControl switch from **Demo only** to **Live data allowed**.
4. Go to **Settings > Access Control > User Permissions** and edit the permission group your supervisors use:
   - Under **Communication and Presence**, set **SwarmControl access** to **Demo (default)** if they should choose between simulated and live data, or to **Live data** if they should always see live contacts. **Live data** cannot be selected until step 3 is done.
   - Under **Quality/Analytics**, turn on **Transcripts**.
   - Turn on **Silent Monitor** if they should see human agent cards.
5. For users who should not see SwarmControl at all, set **SwarmControl access** to **Off**.

### Error codes when enabling live data

| Code | Message (English UI) | Typical fix |
| --- | --- | --- |
| **AS0001** | Turn on Live Lens before enabling live SwarmControl data. | Connect **Live Lens** on its card first. |
| **AS0002** | SwarmControl live mode needs Live Lens installed on this instance (WebSocket URL and Cognito). Update the stack or turn Live Lens on first. | Update the ConnectPath stack to a version with Live Lens support, and confirm the realtime URL and sign-in settings are in place. See [Update your ConnectPath stack](/update-stack/). |
| **AS0003** | Live data cannot be turned off while these security profiles use SwarmControl Live data: (names). Change them to Demo or Off first. | Set **SwarmControl access** to **Demo (default)** or **Off** in each permission group named in the message, then turn the switch off. |

A missing **Transcripts** permission does not produce these codes. Those users see simulated data.

### Turning live data off
{: #turning-live-mode-off}

| Step | Effect |
| --- | --- |
| Set the switch on the **Live Lens** card back to **Demo only** | Supervisors return to the simulated feed. Your stack resources stay in place. The switch is locked while any permission group uses **Live data**. |
| Disable **Live Lens** | Live data turns off too. Permission groups set to **Live data** then see simulated data. |
| Ask ConnectPath support to disable SwarmControl on the instance | SwarmControl returns to demo-only for the whole instance. |
| Ask ConnectPath support to remove SwarmControl from the stack | **Deletes** the SwarmControl turn storage and webhook secret and stops supervisor actions. **Live Lens for Contact Lens continues.** ACXD data requests keep calling the old URLs until you remove them, so disable or repoint your flows first. |

- - - -

## Human agent voice contacts

Human cards show **read-only** Contact Lens real-time transcripts on the same grid as AI agents. Supervisors **cannot** whisper, nudge, intercept, or approve on human contacts from SwarmControl.

### Setup

1. Enable **Contact Lens** real-time analytics on the Amazon Connect instance and on the **voice contact flows** your agents use.
2. Enable **Live Lens** on the ConnectPath instance (the same foundation as AI SwarmControl).
3. Give supervisors **Transcripts** and **Silent Monitor**, and set their **SwarmControl access** to **Demo (default)** or **Live data**.

Transcripts begin streaming as soon as the call is queued, including during IVR and queue time, so supervisors see the conversation before an agent connects.

### Testing

Place a test call to a queue and accept it as an agent. Confirm the contact appears on **SwarmControl → Live** with kind **Human agent** and a streaming transcript.

### Not supported

- Supervisor actions on human contacts from SwarmControl.
- Chat contacts handled by human agents (the human monitor is voice only).
- Channels that do not use Contact Lens.

- - - -

## Verify SwarmControl works

### Checklist

| Step | Pass criteria |
| --- | --- |
| Demo UI | A user whose access is not **Off** opens `/swarmcontrol`, sees **Simulated** data, and the tabs and demo cards load |
| Stack | SwarmControl is enabled, and the three `AiSwarm*` stack outputs are present |
| HTTP preflight | `POST /turn` without the secret returns **401**. With the secret and `{}` it returns **400** `invalid turn request`. |
| ACXD end to end | After the SwarmControl kit is installed, `verify.mjs` passes, and a test chat or call has `TURN#` rows in your turn storage |
| Live UI | The instance is set to **Live data allowed**, and a supervisor with the right permissions and a live source sees the green **Live** status dot and real contact IDs on cards |
| AI actions | Whisper, say next, intercept, and approval all work on a test AI contact |

### Check stack outputs and logs

```bash
export STACK="<your-connectpath-stack-name>"
export PROFILE="<your-aws-profile>"
export REGION="us-east-1"

aws cloudformation describe-stacks --stack-name "$STACK" --profile "$PROFILE" --region "$REGION" \
  --query "Stacks[0].Outputs[?starts_with(OutputKey,'AiSwarm')].[OutputKey,OutputValue]" --output table

aws dynamodb query \
  --table-name "<AiSwarmTableName>" \
  --key-condition-expression "PK = :pk AND begins_with(SK, :pre)" \
  --expression-attribute-values '{":pk":{"S":"AIC#<contactId>"},":pre":{"S":"TURN#"}}' \
  --profile "$PROFILE" --region "$REGION"
```

### Troubleshooting

| Symptom | Likely cause | Action |
| --- | --- | --- |
| `401` on `/turn` | Wrong or missing `x-cp-webhook-secret` on the ACXD data request | Re-fetch the secret from its ARN and re-push the data requests |
| Contact missing on the grid | Wrong instance on the broadcast, or no stored record for the contact yet | Confirm the instance ID and complete at least one turn |
| Contact card shows channel Unknown | The hook flows were installed by an older kit that read the channel from the Connect block | Run `install.mjs` again ([Voice](/swarmcontrol-acxd-setup/#voice)) |
| Validate shows an invalid `previous_redirect` | A hook tail uses an invalid redirect | Use the `cp_returnTo` dispatch registry |
| `unknown_return` escalation | `cp_swarm_returnTo` does not match a registered site | Run `install.mjs` again so the return dispatch is rebuilt |
| Approval stuck on **PENDING** | The supervisor connection dropped | Reconnect, then approve or deny from the detail panel |
| AS0001 or AS0002 when turning on live data | Live Lens is off or not installed | Connect Live Lens and [update the stack](/update-stack/) |
| SwarmControl missing from the navigation | **SwarmControl access** is **Off** in the user's permission group | Set it to **Demo (default)** or **Live data** |
| *"Live data is not available for your account on this instance."* | The instance is set to **Demo only**, Live Lens is not connected, or the user lacks **Transcripts** | Check the **Live Lens** card, then the user's permission group |
| The live data switch is locked | A permission group uses **Live data** | Change that group to **Demo (default)** or **Off** first |
| Human contact does not appear | The supervisor is missing **Silent Monitor**, or Contact Lens real-time is off for the flow | Grant **Silent Monitor** and enable real-time analytics on the voice flow |

For ACXD validator and runtime errors, see [Troubleshooting in the ACXD setup guide](/swarmcontrol-acxd-setup/#troubleshooting).

### Limitations

- **Voice agents:** test voice with a live call before you route production traffic.
- **Flows with custom structure** may need manual hooking. Work with ConnectPath support if a flow does not match the standard patterns.
- **Generative Journey** nodes are not supported. Migrate to standard generative nodes before hooking a flow.

- - - -

## FAQ

**Where is the page?**
`/swarmcontrol` in the ConnectPath web app.

**Do agents need SwarmControl?**
No. By default every user can open the page with simulated data. To hide it from agents, set **SwarmControl access** to **Off** in their permission group.

**Can we use SwarmControl without ACXD?**
With simulated data, yes. Live AI contacts need ACXD flows wired to the SwarmControl API. Human voice cards need Contact Lens and Live Lens.

**Does turning off SwarmControl remove Live Lens?**
No. It removes only the SwarmControl API, turn storage, and webhook secret.

**Where do I get the SwarmControl kit?**
Download it from **[SwarmControl — connect your ACXD agents](/swarmcontrol-acxd-setup/#download)**. It is a worked example—adapt and test it in a non-production workspace. Contact ConnectPath support for production onboarding. Never share API keys or webhook secrets in chat, email, or tickets.

- - - -

## Glossary

| Term | Meaning |
| --- | --- |
| **ACXD** | Amazon Connect Agentic CX Designer. It builds AI agent flows invoked by `ConnectParticipantWithAgenticCX`. |
| **Supervision kit** | Workspace data requests (`turnCaller`, `turnAi`, `requestApproval`), context variables `cp_swarm_*`, hook flows `cpSupervisedInput` and `cpSupervisedOutput`, and the hooks added to your customer flows. |
| **Turn loop** | The ACXD cycle: listen, caller `/turn`, generative draft, AI `/turn`, speak. |
| **Sticky gate** | An approval wait during which AI turns return hold lines until a supervisor decides. |
| **Live Lens** | ConnectPath real-time Contact Lens transcripts and the realtime connection behind them. |
| **Simulated data** | The demo feed shown when live data is not allowed, or when the source is set to **Simulated**. |
| **Kind label** | **AI agent** or **Human agent** on each card. |
| **Attention tier** | **Critical** (pending approval) or **Watch** (intercept armed or escalated). |
