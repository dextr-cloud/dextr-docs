---
title: "ConnectPath FAQ"
permalink: /faq/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

## Getting started

### Who can use ConnectPath?

ConnectPath is an agent desktop for Amazon Connect contact centers. You need an Amazon Connect instance.

### How long does onboarding take?

Allow 20 to 30 minutes. The person who does it needs access to your AWS account. See [Onboarding](/onboarding/).

### Which browsers are supported?

Google Chrome. See [System Requirements](/system-requirements/).

### Where is ConnectPath available?

In the commercial AWS Regions where Amazon Connect is available. Call audio comes from the Region of your Amazon Connect instance. ConnectPath uses Amazon CloudFront to deliver the app quickly in other locations.

### Does every agent need ConnectPath?

No. Agents who use only the Amazon Connect softphone still appear in ConnectPath, with their status and activity. Features between ConnectPath users, such as agent chat, do not work with those agents.

### How do administrators sign in?

Account settings, stack updates, and usage are in the [ConnectPath Admin portal](/admin-portal/). Everything else is in **Settings** in the ConnectPath app.

## Your AWS account

### What does ConnectPath create in our AWS account?

During onboarding, a CloudFormation template creates an IAM role that has the permissions necessary to integrate with your Amazon Connect instance. It also creates the Lambda functions, DynamoDB tables, Kinesis stream, S3 bucket, and other resources that ConnectPath uses. For the full list, see [ConnectPath Architecture](/architecture/).

### Where are contact data and reports stored?

Contact data, reports, and channel attachments are stored in DynamoDB and S3 in your own AWS account. Call recordings and transcripts stay in your Amazon Connect storage.

### Does ConnectPath use encryption?

Yes. ConnectPath encrypts data at rest and in transit.

### What happens if ConnectPath is down?

You can still use the Amazon Connect softphone and admin website.

### Do we need to change our Amazon Connect flows?

Only for some features:

- [Holiday and ad hoc closures](/Implementing-Adhoc-Holiday-Closures-in-ConnectPath/) use a Lambda function block.
- [Live Look](/update-live-look/) uses contact attributes.

Amazon Connect must also send contact records and agent events to a Kinesis stream. This is part of onboarding.

### How do we uninstall ConnectPath?

See [Uninstall ConnectPath](/uninstall/).

## Releases and updates

### How often is ConnectPath updated?

New versions are released every 2 to 3 weeks. Urgent fixes are released when they are needed. See the [release notes](/release-notes/).

### Can we delay or block a release?

There are two kinds of update:

- **The ConnectPath app** is updated for all customers at the same time. You cannot block a release, but you can use [permissions](/Permission-Groups/) to control who sees many of the features.
- **The stack in your AWS account** is updated separately. You can choose the time. See [Update your ConnectPath stack](/update-stack/).

## Data and metrics

### Where do the metrics come from?

From Amazon Connect real-time and historical metrics, contact records, and agent events. For how AWS defines each metric, see the [Amazon Connect documentation](https://docs.aws.amazon.com/connect/latest/adminguide/real-time-metrics-definitions.html).

## Email

### Which email services can we use?

To receive email, ConnectPath uses Amazon SES. Other mail systems can forward to it. To send email, you can use Amazon SES, [Microsoft 365](/Microsoft-Office-365-OAUTH/), [Google](/Configuring-Google-OAUTH-for-Outbound-E-Mail/), or an SMTP server.

### How quickly do emails arrive?

ConnectPath does not check a mailbox on a timer. Amazon SES passes each email to ConnectPath when it arrives, and your flow then routes it to a queue.

### Can agents reply to emails?

Yes. Agents can reply, reply to all, and forward. See [Engage: Email](/engage-email/).

## API

### Does ConnectPath have an API?

Yes, for users and for the directory. See [API](/api/).

## Pricing

### How much does ConnectPath cost?

See the [AWS Marketplace listing](https://aws.amazon.com/marketplace/pp/prodview-zdjgbrn7qdlg4/). You also pay AWS for Amazon Connect and for the resources in your account.

### Do we pay for an administrator who signs in only now and then?

Yes. Time spent signed in to ConnectPath counts for every user, including administrators.

### Is there a reseller program?

Yes. ConnectPath has a revenue sharing program for referrals and for resellers. Contact your ConnectPath representative.

## Support

### How do we get help?

Start with [Troubleshooting](/troubleshooting/). To open a ticket, see [Support](/support/), or email [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
