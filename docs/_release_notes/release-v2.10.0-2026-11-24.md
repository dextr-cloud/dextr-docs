---
title: "v2.10.0"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2026-11-24T00:00:00.000Z
layout: single
toc: true
toc_sticky: true
categories:
- Release Notes
sidebar:
nav: "docs"
---

## ConnectPath Release Notes, November 24th 2026

## New and Improved

---

### Longer instance aliases

Added support for longer instance aliases (up to 39 characters) when setting up data lake storage.

---

## Fixes

---

### Directory click-to-call

Fixed an issue introduced in release 2.9 where clicking a phone number in the Directory did not place the call.

---

### SwarmControl Intercept

CS0048306, CS0048292
Fixed an issue where using Intercept in SwarmControl did not fully take over the call, and allowed more than one supervisor to intercept the same call at the same time.

---

### SwarmControl supervisor controls

Fixed an issue in SwarmControl where the supervisor control buttons (whisper, nudge, and override) could be pushed out of view while an announcement banner was showing.

---

### One-Click Email channel deletion

Fixed an issue where deleting a One-Click Email channel could stop partway through and leave parts of the channel setup behind.

---

### QuickSight first-time setup

Fixed an issue that could cause deploying QuickSight for V2 Historical Reports to fail during first-time setup.

---

### Secure Custom Links

Custom Links now require a secure (`https://`) web address when they are added or edited. We recommend reviewing your existing Custom Links and updating any that still use `http://` to `https://`.

---
