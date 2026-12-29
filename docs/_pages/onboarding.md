---
title: "Onboarding"
permalink: /onboarding/
redirect_from:
  - /setup-guide/
  - /migration/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Onboarding connects one Amazon Connect instance to ConnectPath. You subscribe in AWS Marketplace, create a ConnectPath account, then follow a five-step wizard in the ConnectPath Admin portal. Allow 20 to 30 minutes. You move between the Admin portal and the AWS console.

Repeat the wizard for each instance. You sign up only once.

## Before you start

Make sure that you have:

- Permission to deploy CloudFormation stacks in the AWS Region of your Amazon Connect instance. The stack creates IAM roles, so you also need permission to create those.
- Permission to use **Log in for emergency access** on the instance in the Amazon Connect console.
- Permission to change **Application integration** and **Data streaming** on the instance.
- An instance alias of **31 characters or fewer**. AWS does not let you rename an alias. If yours is longer, use another instance or contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
- A browser that allows pop-ups from `https://go.connectpath.cx`. See [System Requirements](/system-requirements/).

## Subscribe and create your account

1. Open the [ConnectPath listing in AWS Marketplace](https://aws.amazon.com/marketplace/pp/B088NHJ9H5) and subscribe. AWS then sends you to the ConnectPath sign-up page.
2. Check the product shown under **Tier**. You cannot change it here.
3. Enter your **AWS Account Number** (12 digits).
4. Enter a **Notification email**. Check it carefully. ConnectPath sends account and deployment notices to it. Until your account is connected to AWS, it can also receive sign-in codes.
5. Accept the EULA and TOS, then choose **Sign Up**.
6. Choose **Start onboarding**.

A free trial lasts **14 days**, counted from the day you finish onboarding.

If you leave before you finish, sign in to the Admin portal again with an [email code](/admin-portal/#sign-in-with-an-email-code). To add another instance later, [sign in to the Admin portal](/admin-portal/) and choose **Add instance** on the **Instances** page.

## Step 1: Verify your Connect instance

1. In the [Amazon Connect console](https://console.aws.amazon.com/connect/), open your instance.
2. Under **Application integration**, add `https://go.connectpath.cx` as an approved origin.
3. Under **Overview**, copy the **Access URL**.
4. Choose **Log in for emergency access**. This signs you in to the instance as an administrator. Stay signed in, in the same browser.
5. In the wizard, select your **Subscription**.
6. Paste the Access URL into **Instance access URL**. It looks like `https://your-alias.my.connect.aws`.
7. Choose **Verify instance & continue**.

If the instance is registered under another ConnectPath subscription, the wizard asks whether to replace it. Replacing moves the instance, its settings and its usage to your subscription. You then prove that you own it in step 2.

## Step 2: Grant ConnectPath access

This step creates a CloudFormation stack named `dextr-<alias>` in your AWS account.

1. Choose **Open CloudFormation**. AWS opens in a new tab with the stack details filled in.
2. Review the stack, acknowledge the IAM notice, and choose **Create stack**.
3. Wait for the status **CREATE_COMPLETE**. This usually takes 5 to 15 minutes.
4. Return to the wizard and choose **Check stack status**.
5. When **Stack complete**, **IAM role registered** and **Role assumable** are all checked, choose **Stack ready — continue**.

Going back in the wizard does not delete the stack.

### If the wizard says the stack already exists

When you replace a registration, the wizard asks you to tag the existing stack instead of creating one. The tag proves that you can update the stack. It does not change the stack's resources.

1. Open the `dextr-<alias>` stack in CloudFormation and choose **Update**.
2. Keep the current template and the current parameters.
3. On the options page, add a tag. The key is `connectpath-claim`. The value is the code shown in the wizard.
4. Acknowledge the IAM notice and submit the update.
5. Return to the wizard. It checks for the tag every 15 seconds.

### What the stack creates

| Resource | Used for |
| --- | --- |
| IAM role | Used by ConnectPath to work in your AWS account |
| DynamoDB tables | ConnectPath data for this instance |
| Lambda functions | Stream processing, closure schedules and background work |
| S3 bucket | Files such as reports, exports and email content |
| Kinesis stream | Contact records, agent events and contact events |
| EventBridge rule | Sends Amazon Connect contact events to ConnectPath, for Live Look and Live Lens |

AWS bills you for these resources. For the full list, see [ConnectPath Architecture](/architecture/).

> **Do not create the EventBridge rule yourself.** Earlier versions of our setup guide asked for this. The stack now creates it. If your instance was set up a long time ago, [update the stack](/update-stack/) instead.

## Step 3: Turn on data streaming

The wizard shows the name of the stream that the stack created: `dextr-<alias>-connectStream`.

1. In the Amazon Connect console, open your instance and choose **Data streaming**.
2. Select **Enable data streaming**.
3. Under **Contact records**, choose **Kinesis stream** and select the stream.
4. Under **Agent events**, select the same stream. ConnectPath needs both.
5. Choose **Save**.
6. In the wizard, select the checkbox that confirms both settings, then choose **I've enabled streaming — continue**.

If the stream is not in the list, check that the stack reached **CREATE_COMPLETE**, then use the refresh button on the AWS page.

If the instance already streams to another Kinesis stream that you need to keep, read [Use an existing Kinesis stream](/kinesis/) before you change it.

## Step 4: Company and preferences

| Field | Required | Notes |
| --- | --- | --- |
| **Notification email** | Yes | Receives account and deployment notices. This entry cannot be used to sign in. |
| **First name**, **Last name**, **Phone** | No | |
| **Company name** | Yes | Shown to your agents and on invoices |
| **Company address** | No | |
| **Agent sign-in** | Yes | **Local (Cognito)**: usernames and passwords managed in ConnectPath. **SAML**: agents sign in through your identity provider. |
| **SAML login URL** | With SAML | The link that your identity provider gives agents to start sign-in |
| **Timezone** | Yes | Used for schedules and reports |
| **Geolocation tracking** | No | When on, agents' browsers ask for their location at sign-in. ConnectPath stores it with usage records. |

Choose **Save preferences & continue**.

## Step 5: Review and finish

1. Check the summary. Choose **Edit** to go back to a step.
2. Choose **Finish onboarding**, then confirm.

You cannot undo this from the wizard. To start again for the same instance, contact ConnectPath support.

ConnectPath then checks the stack and the role, and reads your Amazon Connect configuration. The instance appears on the **Instances** page.

## After onboarding

1. On the **Instances** page, choose **Open** next to the instance, and sign in. See [Login](/login/). The address for your agents is `https://go.connectpath.cx/<alias>`.
2. Make a test call. Then open **Settings > Addons > Integrations / Extensions** and check that the **Amazon Connect Event Streams** card shows recent events.
3. In the Admin portal, open **Account Profile** and add the people who should [receive notices](/admin-portal/#account-profile).
4. Choose [when stack updates install](/update-stack/).
5. Set up what your team needs: [users](/users/), [notifications](/notification/), [Live Look](/update-live-look/) and [closures](/Implementing-Adhoc-Holiday-Closures-in-ConnectPath/).

From now on, sign in to the Admin portal [with your AWS account](/admin-portal/#sign-in-with-your-aws-account). Email codes stop working once your account is connected.
