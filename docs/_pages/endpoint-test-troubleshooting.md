---
title: "Endpoint Test Troubleshooting"
permalink: /endpoint-test-troubleshooting/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

The Amazon Connect Endpoint Test Utility checks whether an agent's browser, audio devices and network are ready for Amazon Connect. Use this page to find the check that failed and what to do about it.

## Run the test

1. In ConnectPath, open the user menu in the sidebar and choose **Help & support**.
2. Choose **Go to Diagnostics**.
3. Under **Amazon Connect Endpoint Test Utility**, choose **Go to test utility**. It opens in a new tab.
4. Allow microphone access if the browser asks for it.

Run the test on the affected agent's computer, on the network they normally use. Results from another computer or network may not show the problem.

## Browser and device checks

| Problem | What to do |
|---|---|
| Online | Check that the computer has a working internet connection. If it uses a VPN, check that the VPN is connected. |
| Browser | Use Google Chrome and keep it up to date. See [System Requirements](/system-requirements/). |
| WebRTC | Clear the browser cache and restart the browser. If it still fails, ask your IT team whether a browser policy or extension is blocking WebRTC. |
| Microphone | Check that the microphone is plugged in and not muted, and that the right one is selected in your computer's sound settings. Try another microphone if you have one. |
| Microphone access | Allow the browser to use the microphone. In Chrome, click the icon to the left of the web address, open the site settings and set **Microphone** to **Allow**. Then reload the page. Also check that your operating system lets Chrome use the microphone. |
| Speakers | Check that the speakers or headset are plugged in and not muted, and that the right output is selected in your computer's sound settings. |

If another application is holding the audio device, see [Turning Off Exclusive Control of Audio Devices](/Turning-Off-Exclusive-Control-of-Audio-Devices/).

## Latency checks

Look at the result for your own Amazon Connect instance, or for the AWS Region it runs in. You can ignore the other Regions.

AWS recommends an average latency of no more than 300 ms. Higher latency can cause audio problems. If yours is higher:

- Use a wired connection instead of Wi-Fi.
- Close downloads, video streams and other applications that use a lot of bandwidth.
- If you use a VPN, ask your IT team whether Amazon Connect traffic can bypass it.
- Run the test again. If only some agents are affected, compare results from different locations to narrow down the network at fault.

## Media connectivity checks

A failed media check usually means that a firewall, VPN or proxy is blocking call audio. Ask your network team to:

- Allow outbound UDP traffic on port 3478 to the Amazon Connect softphone media endpoints for your Region.
- Check the rest of the network against the AWS guide, [Set up your network](https://docs.aws.amazon.com/connect/latest/adminguide/ccp-networking.html).

If the network is set up correctly and the check still fails for everyone, look for an Amazon Connect event in your Region on the [AWS Health Dashboard](https://health.aws.amazon.com/health/status).

## If the problem continues

Download the test results from the utility as a JSON file and attach them to your [support ticket](/support/#support-tickets). The [Troubleshooting](/troubleshooting/) page lists the other details to collect, and [ConnectPath Log Generation](/ConnectPath-Log-Generation/) explains how to capture logs.

For more about the utility, see the AWS page [Validate connectivity with the Endpoint Test Utility](https://docs.aws.amazon.com/connect/latest/adminguide/check-connectivity-tool.html).
