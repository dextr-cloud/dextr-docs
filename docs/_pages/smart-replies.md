---
title: "Smart Replies"
permalink: /smart-replies/
redirect_from:
  - /smartscripts/
  - /smartscripts
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Smart Replies suggests answers to a customer's message. The agent chooses a suggestion, edits it if needed and sends it. ConnectPath never sends a suggestion by itself.

Smart Replies works with chat, SMS and email. It uses the Claude Haiku 4.5 model in Amazon Bedrock, through your own AWS account.

## Before you start

You need:

- The **Smart replies** permission for each agent's group.
- Someone who can sign in to your AWS account and enable the model. This is done once for the account.

## Enable the model in AWS

ConnectPath can use the model but does not have permission to subscribe to it for you. An AWS administrator must do this once.

The administrator needs these AWS permissions: `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe`, `aws-marketplace:ViewSubscriptions` and `bedrock:InvokeModel`. The AWS account needs a valid payment method.

1. Sign in to the AWS account that contains your Amazon Connect instance.
2. Open the Amazon Bedrock console.
3. Open **Model catalog** and choose **Claude Haiku 4.5**.
4. If AWS asks for use case details, complete the form. Anthropic models need this once per AWS account, or once in the management account of an AWS organization.
5. Open the model in the playground and send a short message. The first message accepts the model's license terms and starts the subscription.
6. Wait up to 15 minutes, then try Smart Replies in ConnectPath.

You don't need to repeat this in other AWS Regions. The subscription covers the whole account.

For the current AWS steps, see [Access Amazon Bedrock foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html).

### If your organization restricts AWS Regions

ConnectPath calls the model through a global inference profile. A service control policy (SCP) that denies some Regions can block these calls, even when the model is enabled. Ask your AWS team to allow the global profile. AWS explains the policy change in [Global cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/global-cross-region-inference.html).

## Give agents permission

1. Go to **Settings** > **Access Control** > **User Permissions**.
2. Open the permission group.
3. Under **Communication and Presence**, set **Smart replies** to **Enabled**.
4. Save the group.

The built-in Admin and Agent groups have it enabled. New groups do not. See [Permission Groups](/Permission-Groups/).

## Use Smart Replies

### Chat and SMS

1. Open the conversation.
2. Click the message you want to answer.
3. Choose one of the suggestions under **Smart replies for**. The text goes into the message box.
4. Edit the text if needed, then send it.

### Email

1. Start writing an email.
2. Highlight text in the message you are writing. ConnectPath suggests answers to that text, so you can paste the customer's question there first.
3. Choose the **AI** button.
4. Choose a suggestion. ConnectPath adds it to your message. Check the text, then send the email.

### Summarize an email

In an email conversation, highlight some text and choose **Summarize**. ConnectPath shows a **Summary** of that text.

## How your data is handled

- ConnectPath sends the text that the agent clicks or highlights to Amazon Bedrock. The request goes through the ConnectPath service and uses your AWS account.
- AWS bills the model usage to your AWS account.
- The global inference profile lets AWS process a request in any supported commercial AWS Region. If your data must stay in one Region or country, don't enable Smart Replies.
- AWS states that Amazon Bedrock does not share your prompts and responses with model providers, and that they are not used to train the models. See [Amazon Bedrock data use](https://repost.aws/knowledge-center/amazon-bedrock-model-data-use).

## Troubleshooting

| Code | Meaning | What to do |
| --- | --- | --- |
| AI0001 | Not authorized | Complete [Enable the model in AWS](#enable-the-model-in-aws), and check for an SCP that blocks Amazon Bedrock. |
| AI0002 | Model not found | Check that Claude Haiku 4.5 is enabled in the AWS account that contains your Amazon Connect instance. |
| AI0003 | Region not found | Contact ConnectPath support. |
| AI0004 | Additional configuration is required | Complete [Enable the model in AWS](#enable-the-model-in-aws). If you already did, check [Region restrictions](#if-your-organization-restricts-aws-regions). |
| AI0005 | The model is not ready | Wait a few minutes and try again. |
| AI0006 | No text was sent | Click a message that has text, or highlight some text first. |
| AI0007 | The response could not be read | Try again, or use shorter text. |
| AI0008 | The model identifier is not valid | Contact ConnectPath support. |
| ERR0000 | No Smart Replies available at this time | Try again later. |

| Problem | What to check |
| --- | --- |
| Clicking a message shows no suggestions, or the **AI** button is missing | The agent's group has **Smart replies** enabled. |
| "Please highlight some text first." | For suggestions, highlight text in the message you are writing. For a summary, highlight text in the email conversation. |

If the problem continues, send the code to [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
