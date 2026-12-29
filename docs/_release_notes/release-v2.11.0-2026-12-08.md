---
title: "v2.11.0"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2026-12-08T00:00:00.000Z
layout: single
toc: true
toc_sticky: true
categories:
- Release Notes
sidebar:
nav: "docs"
---

## ConnectPath Release Notes, December 8th 2026

Reminder: As noted in the 2.10.1 release notes, we are beginning the process of updating the ConnectPath components that reside within your AWS account. If you update your stack yourself between releases, by going to [https://go.connectpath.cx/admin/](https://go.connectpath.cx/admin/) and selecting Upgrade/Install, your instance will be skipped. For how to sign in to the Admin portal with the new authentication process, see [ConnectPath Admin portal](/admin-portal/). If you'd rather do the upgrade yourself, you can opt out by emailing connectpathsupport@cloudhesive.com with the date your instance will be updated by. We know many customers minimize change at this time of year for business reasons, so we're flexible on timing. Going forward, if you update within 14 days of each release, we'll skip your instance.

## New and Improved

---

### Softphone status updates

CS0048346
ConnectPath now detects when an agent's softphone stops receiving status updates and prompts the agent to reload, helping prevent an outdated "Available" status and missed calls.

---

### Faster queue metrics dashboards

Queue metrics dashboards now refresh faster on lower-traffic instances, so updates appear shortly after each call.

---

## Fixes

---

### SwarmControl controls in shorter windows

Fixed an issue in SwarmControl where the guidance box and the Whisper, Nudge, Override, and Intercept controls in the contact detail panel could be cut off and unreachable in shorter browser windows when a banner was showing.

---

### Instance Settings save

Fixed an issue where some Instance Settings, such as Presented Not Answered, failed to save in some scenarios.

---

### Spell Check in the Script editor

Ticket#79300942
Fixed an issue where the Spell Check option in the Script editor returned an error instead of corrected text.

---

### Historical Reports V2 redeploy

Fixed an issue where re-deploying Historical Reports V2 could fail when the connected QuickSight account contains non-ConnectPath data sources in some scenarios.

---
