---
title: "ConnectPath Architecture"
permalink: /architecture/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

ConnectPath is a software service that works with the Amazon Connect instance in your own AWS account. Part of it runs in ConnectPath's AWS account, and part of it runs in yours. This page describes the part in your account: what it is, what it is for, and what you are responsible for.

## How it fits together

To work with your Amazon Connect instance, ConnectPath needs access and permissions. An Identity and Access Management (IAM) role and in-line policy provide them. A CloudFormation template creates the role during [onboarding](/onboarding/), together with the resources on this page.

1. Amazon Connect sends contact records and agent events to a Kinesis data stream. Amazon EventBridge adds contact events.
2. Lambda functions in your account read the data, store it in DynamoDB, and send updates to ConnectPath.
3. Your users see the result in the ConnectPath app.

Contact data, reports, and attachments that ConnectPath stores in DynamoDB and S3 stay in your AWS account. AWS bills you for the resources in your account.

## Names

The CloudFormation stack is named `dextr-<alias>`, where `<alias>` is your Amazon Connect instance alias. Most resources in it start with the same name. "Dextr" is an earlier name for ConnectPath.

The resources below are those in the current stack version. An older stack can have fewer. To get the current version, see [Update your ConnectPath stack](/update-stack/).

## AWS services in your account

| Service | Created by | Used for |
| --- | --- | --- |
| Amazon Connect | You | Your contact center |
| IAM | Stack | The role that ConnectPath uses, and one or more roles for the Lambda functions |
| Amazon EventBridge | Stack | A rule that forwards Amazon Connect contact events and Contact Lens events, an event bus for ConnectPath, and schedules |
| Amazon Kinesis Data Streams | Stack, or your own stream | Contact records and agent events |
| AWS Lambda | Stack | Processing. See [Lambda functions](#lambda-functions). |
| Amazon SQS | Stack | Queues between the functions, and queues for messages that failed |
| Amazon DynamoDB | Stack | ConnectPath data, and a second table for Live Lens |
| Amazon S3 | Stack | Reports and channel attachments |
| Amazon API Gateway | Stack | The WebSocket connection for [Live Lens](/live-lens/) |
| AWS KMS | Stack | The encryption key for the Live Lens table |
| Amazon CloudWatch | Stack | Logs and alarms |
| AWS Backup | Stack | Daily backups of the DynamoDB tables |
| Amazon SES | You, or the email setup | The [email channel](/E-Mail-Wizard/), if you use it |

You do not need to create the EventBridge rule by hand. You also do not need to raise AWS quotas for ConnectPath itself. If you use SMS or email channels that create tasks, set your Amazon Connect quota for concurrent tasks to match your expected volume.

Integrations that you install, such as [SwarmControl](/swarmcontrol/), Historical Reports V2, or [video calls](/Video-Channels/), add more resources.

### Lambda functions

These functions are always present. Each name starts with `dextr-<alias>-`.

| Function | Purpose |
| --- | --- |
| `streamHandler` | Reads the Kinesis stream and passes on each event |
| `streamAgentProc` | Processes agent events |
| `strSubCtr`, `strSubConnect`, `strSubProfile` | Process contact records, contact events, and related updates |
| `schedule` | Checks [holiday and ad hoc closures](/Implementing-Adhoc-Holiday-Closures-in-ConnectPath/) from your flows |
| `addCallToQueue` | Used by older flows for Live Look. New flows use [contact attributes](/update-live-look/) instead. |
| `generalDaemon` | Runs scheduled work |
| `heartbeat` | Reports the stack's health and version to ConnectPath |
| `updater` | Installs [stack updates](/update-stack/) |
| `llWsAuth`, `llWsConnect`, `llWsDisconnect`, `llWsDefault` | Handle Live Lens connections |
| `llIngest`, `llBroadcast` | Process Live Lens transcripts and send them to users |

If SwarmControl is enabled on the stack, it adds `llAiControl` and `llEscalation`. Email webhook channels add a function with `webhookHandler` in its name.

Do not change these functions, their runtime, or their triggers by hand. Stack updates manage them.

### Kinesis

The stack creates one stream with one shard, 24 hours of retention, and KMS encryption. This suits most contact centers. To use a stream that you already have, see [Use an Existing Kinesis Stream](/kinesis/).

### DynamoDB

The tables use on-demand capacity and are encrypted. Do not read from or write to them directly.

### S3

The bucket has versioning turned on. Objects move to the S3 Glacier Instant Retrieval storage class after 2,555 days (about 7 years).

## Backups

| Data | What the stack does | What you do |
| --- | --- | --- |
| DynamoDB | Backs up both tables every day with AWS Backup, and keeps each backup for 30 days. Point-in-time recovery is also on for the main table. | Add your own backups if you must keep data for longer. |
| ConnectPath S3 bucket | Keeps earlier versions of objects | Back it up in line with your own policies. |
| Amazon Connect S3 bucket (recordings and transcripts) | Nothing | Back it up in line with your own policies. |

## Third-party services

| Service | Used for | Required |
| --- | --- | --- |
| Twilio STUN and TURN | Audio for agent-to-agent calls and supervisor monitoring | Yes, included with ConnectPath |
| Twilio | SMS, MMS, and WhatsApp channels | No. You use your own account. See [Outbound SMS](/outbound-sms/). |

## Security reviews

ConnectPath has completed an AWS [Foundational Technical Review](https://aws.amazon.com/partners/foundational-technical-review/). You can check this on the [CloudHesive partner profile](https://partners.amazonaws.com/partners/001E000000qK5f6IAC/CloudHesive).

ConnectPath also takes part in [AWS Marketplace Vendor Insights](https://aws.amazon.com/blogs/aws/aws-marketplace-vendor-insights-simplify-third-party-software-risk-assessments/). Through it, you can request a report on ConnectPath's security controls, including CloudHesive's annual SOC 2 Type 2 report. Start from the [AWS Marketplace listing](https://aws.amazon.com/marketplace/seller-profile?id=8ede04c0-e9d6-45ae-a327-231729732a50).
