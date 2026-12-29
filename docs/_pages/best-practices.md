---
title: "Best Practices"
permalink: /best-practices/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

## For agents

- **Use one ConnectPath tab.** Opening ConnectPath or the Amazon Connect softphone in more than one tab or browser can cause missed calls and wrong statuses.
- **Connect your headset before you sign in.** Keep it connected and turned on until the end of your shift. This applies to USB, Bluetooth, and audio jack headsets.
- **Sign out at the end of your shift.** Closing the tab does not sign you out right away.
- **Keep Chrome up to date.** See [System Requirements](/system-requirements/).

## For IT teams

- **Turn off sleep, hibernation, and other power saving** on agent computers during working hours. After a computer wakes up, ConnectPath may not reconnect correctly.
- **Keep the ConnectPath tab active in Chrome.** See [Chrome suspends the tab](/troubleshooting/#chrome-suspends-the-tab).
- **Allow the required hosts** on every network that agents use, including VPNs.

## For administrators

- **Keep your stack up to date.** In the Admin portal, choose an update window that suits your business. If you have a test instance in the same AWS account, mark the live one as a **Production environment** so that updates reach the test instance first. See [Update your ConnectPath stack](/update-stack/).
- **Keep notification emails current.** ConnectPath sends stack update results and other account notices to them. Use a shared mailbox, or list more than one person. See [ConnectPath Admin portal](/admin-portal/).
- **Test permission changes** with one user before you apply them to a whole team. See [Permission Groups](/Permission-Groups/).
- **Save a version** before you move agents between queues. See [Queues](/queue-management/).

## SMS and email volume

SMS and email contacts in ConnectPath can use Amazon Connect tasks. When they do:

- Set your Amazon Connect quota for concurrent tasks to your expected peak, counting SMS and email together.
- Check the limit on contacts in queue, on the queue and in your flows. Amazon Connect rejects contacts above that limit.
