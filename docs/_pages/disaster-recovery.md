---
title: "Disaster Recovery"
permalink: /disaster-recovery/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

**Warning: changes on this page affect live traffic.** When you save a new distribution, Amazon Connect starts to move calls, agents and sign-in to the other AWS Region. There is no confirmation step. Agree on a time and test plan with your team first.
{: .notice--danger}

ConnectPath can use Amazon Connect Global Resiliency. You keep a copy of your Amazon Connect instance in a second AWS Region, and move calls and agents to it if the first Region has a problem. The **Disaster Recovery** page controls that move.

## Before you deploy

**Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) before you deploy anything.** The deployment has several parts that must be done in order, and the first two cannot be removed without help. It also creates a second Amazon Connect instance, which AWS bills to your account.

AWS has its own requirements:

- Global Resiliency is available only in some Regions, and only between certain pairs of Regions.
- AWS must give your account access. Ask your AWS account team.

See [Set up Amazon Connect Global Resiliency](https://docs.aws.amazon.com/connect/latest/adminguide/setup-connect-global-resiliency.html) and [Get started with Global Resiliency](https://docs.aws.amazon.com/connect/latest/adminguide/get-started-connect-global-resiliency.html) in the AWS documentation.

## Permissions

The permission is off unless an administrator grants it in **Settings > Access Control > User Permissions**.

| **Disaster Recovery** permission | Allows |
| --- | --- |
| **View** | See the page |
| **Edit** | Change traffic, phone numbers and users |

Give **Edit** only to people who are allowed to move live traffic.

## Open the page

Go to **Settings > Addons > Disaster Recovery**.

- **User Active Region** lists each agent with their status, their ConnectPath Region and their Amazon Connect Region. Two charts show how many agents are in each Region. Use the refresh button to update them.
- **Traffic Distribution Group** lists your groups. A traffic distribution group decides how calls and agents are divided between the two Regions.
- **Phone Numbers** shows which group each number belongs to.
- **Users** shows which group each user belongs to.

## Prepare

### Create a group

1. Open the **Traffic Distribution Group** tab and choose **+New Group**.
2. Enter a **Name** and **Description**.
3. Choose **Create**.

### Add a phone number to a group

1. Open the **Phone Numbers** tab and edit the number.
2. Choose the **Traffic Distribution Group**.
3. Choose **Save Changes**.

### Add users to a group

1. Open the **Users** tab and select the users.
2. Choose **Assign Users**, choose the group, then choose **Assign**.

To take users out of a group, select them and choose **Remove Users**.

## Move traffic to the other Region

1. Open the **Traffic Distribution Group** tab and edit the default group.
2. Set the distribution:

| Setting | What it moves |
| --- | --- |
| **Agent** | The share of agents in each Region, in steps of 10% |
| **Telephony** | The share of calls in each Region, in steps of 10% |
| **Sign In** | Whether people can sign in through each Region. Only some groups have this. |

3. To move everything, give the other Region 100% of **Agent** and **Telephony**, and set its **Sign In** to **Yes**.
4. Check the Region names and the values. Then choose **Save Changes**. The change starts immediately.
5. Repeat for every other group that has phone numbers or users.
6. Refresh the Region charts until your agents show the new Region.

This page does not move queued callbacks. Plan for how your team handles callbacks that are waiting when you move.

To move back, do the same steps with the original values.

## Delete a group

Edit the group and choose **Delete Group**. Move its phone numbers and users to another group first. You cannot delete the default group.
