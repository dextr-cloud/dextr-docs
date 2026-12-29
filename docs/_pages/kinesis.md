---
title: "Use an Existing Kinesis Stream"
permalink: /kinesis/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

ConnectPath reads contact records and agent events from Amazon Kinesis Data Streams. By default it uses the stream that your ConnectPath stack creates, named `dextr-<alias>-connectStream`.

If your Amazon Connect instance already sends this data to a stream of your own, you can keep that stream. Your ConnectPath stack connects to it.

## Before you start

- The stream must be a **Kinesis data stream**. ConnectPath cannot read from an Amazon Data Firehose stream.
- The stream must be in the same AWS account and Region as your Amazon Connect instance.
- You need access to the AWS console and to the [ConnectPath Admin portal](/admin-portal/).

## Set up the stream

1. In the AWS console, open Amazon Connect and select your instance.
2. Open **Data streaming**.
3. Check that streaming is on, and that **Contact records** and **Agent events** each use a Kinesis stream. They can use the same stream or two different ones.
4. In the Admin portal, open the instance and choose the **Upgrade/Install** tab.
5. Choose **Update Stack**. The update looks up the streams that Amazon Connect uses and connects them to ConnectPath.

**Update Stack** is shown only when a newer stack version is available. If it is not shown, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) and ask to have your streams connected.

Do not add a Kinesis trigger to a ConnectPath Lambda function by hand. A trigger that you add is not part of the stack, so stack updates do not manage it.

## Check that it works

1. In ConnectPath, go to **Settings > Addons > Integrations / Extensions**.
2. Find the **Amazon Connect Event Streams** card.
3. Make a test phone call and stay on the line until it connects.

Within a minute, **CTR**, **Agent**, and **Contact** should each show the time of a recent event.

If you change the stream in Amazon Connect later, the stack must be updated again.
