---
title: "Custom Links"
permalink: /Custom-links-in-ConnectPath/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Custom links add websites to the ConnectPath side navigation, so agents can open the tools they use without leaving ConnectPath. Go to **Settings** > **Setup** > **Custom Links**.

## Before you start

You need the **Custom Links** permission in your [permission group](/Permission-Groups/). View lets you open the page. Create, Edit and Remove must be granted separately.

Agents don't need this permission to use the links.

## Add a link

1. Choose **Create**.
2. Enter the **Tab name**. This is the text people see.
3. Enter the **URL**. It must start with `https://`.
4. Enter a **Group**. Type any name.
5. Choose the **Type**.
6. Choose whether to open the link in a **Browser Tab**.
7. Choose **Create**.

| Field | Option | Result |
| --- | --- | --- |
| **Type** | **Global** | Everyone sees the link. |
| | **Private** | Only you see the link. |
| **Browser Tab** | On | The site opens in a new browser tab. This is the default. |
| | Off | The site opens inside ConnectPath. |

Some websites do not allow other applications to display them. If a site stays blank inside ConnectPath, turn on **Browser Tab**.

## Change or remove a link

Use the actions in the list to test, edit or delete a link. After you edit a link, choose **Update**.

## Links that start with http

Links added in the past may start with `http://`. They still open in a new browser tab, but they do not open inside ConnectPath. Edit the link to use `https://`, or turn on **Browser Tab**.
