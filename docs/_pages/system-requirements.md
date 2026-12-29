---
title: "System Requirements"
permalink: /system-requirements/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

ConnectPath runs in the browser and works with your Amazon Connect instance. Your computers and network must meet the [Amazon Connect requirements](https://docs.aws.amazon.com/connect/latest/adminguide/ccp-agent-hardware.html) and the ones on this page.

## Computer

- A modern computer with a 2-core CPU and 4 GB of memory available for ConnectPath.
- About 100 Kb/s of bandwidth for each agent who is on a call.
- A headset, preferably USB. Avoid built-in microphones and speakers, and earbuds. ConnectPath also has built-in support for Jabra headsets.

## Browser

Use the current version of **Google Chrome**.

In browsers that ConnectPath does not recognize as Chrome, such as Firefox, you see the message **Browser Compatibility Issue**. You can continue, but results may vary. This message also appears in Chrome on an iPhone or iPad.

### Browser permissions

Allow these for `https://go.connectpath.cx`:

| Permission | Why |
| --- | --- |
| **Pop-ups** | Amazon Connect sign-in opens in a pop-up window. Custom links and some integrations also open in a new window. |
| **Microphone** | Needed for calls. |
| **Sound** | Lets the browser play ringtones. |
| **Notifications** | Shows a desktop alert when a team member raises a hand. |

In Chrome, select the icon to the left of the web address, open the site settings, and set each one to **Allow**.

## Network

Allow outbound traffic from your users' computers to the hosts below. HTTPS and WSS (secure WebSocket) both use TCP port 443. If your network uses a proxy, make sure that it does not block or close WebSocket connections.

### ConnectPath

| Host | Protocol | Used for |
| --- | --- | --- |
| `go.connectpath.cx` | HTTPS | The ConnectPath app and the Admin portal |
| `go.dextrflex.com` | HTTPS | Images in the Admin portal |
| `*.api.dextr.cloud` | HTTPS | ConnectPath services |
| `*.graphql.flex.dextrflex.com` | HTTPS and WSS | App data and live updates |
| `*.ws.dextrflex.com` | WSS | Agent status and live updates |
| `*.amazonaws.com` | HTTPS and WSS | Sign-in, attachments, recordings, and reports. [Live Lens](/live-lens/) and [SwarmControl](/swarmcontrol/) open a WebSocket to `*.execute-api.<region>.amazonaws.com`. |
| `fonts.googleapis.com`, `fonts.gstatic.com` | HTTPS | Fonts |
| `docs.connectpath.cx` | HTTPS | This documentation |

### Amazon Connect

| Host | Protocol | Used for |
| --- | --- | --- |
| `*.my.connect.aws` | HTTPS and WSS | Your Amazon Connect instance. Older instances use `*.awsapps.com`. |
| `tools.connect.aws` | HTTPS | The [endpoint test](/endpoint-test-troubleshooting/) and the call log analyzer |

Amazon Connect needs more hosts and ports than these, including UDP port 3478 for call audio. See [Set up your network](https://docs.aws.amazon.com/connect/latest/adminguide/ccp-networking.html) in the AWS documentation for the full list.

### Agent-to-agent calls and monitoring

ConnectPath uses Twilio STUN and TURN servers to connect audio between ConnectPath users. Allow the hosts and ports in [Twilio STUN/TURN regions](https://www.twilio.com/docs/stun-turn/regions).

### Amazon Chime

Allow these if you use [video calls](/Video-Channels/) or audio through Amazon Chime:

| Host | Protocol |
| --- | --- |
| `*.chime.aws` | HTTPS, WSS, and UDP port 3478 |
| `*.sdkassets.chime.aws` | HTTPS |

## Virtual desktops (VDI)

You can use ConnectPath in a virtual desktop. Test call quality in your own setup before you roll it out. For how to design it, see [Use Amazon Connect in a VDI environment](https://docs.aws.amazon.com/connect/latest/adminguide/using-ccp-vdi.html).

## Session length

A session lasts up to 12 hours, which is the Amazon Connect limit. ConnectPath then signs the user out. Sign out at the end of a shift and sign in again at the start of the next one.

If a computer meets these requirements and still has problems, see [Troubleshooting](/troubleshooting/) or contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
