---
title: "Block Callers"
permalink: /block-callers/
redirect_from:
  - /caller-blocking/
  - /Setting-up-a-block-on-Anonymous-callers/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

You can stop unwanted calls in your Amazon Connect flow, before they reach an agent. This page covers two methods:

| Method | What it blocks | What you need |
|---|---|---|
| [Block anonymous callers](#block-anonymous-callers) | Callers who hide their number | A change to your flow |
| [Block numbers by disposition](#block-numbers-by-disposition) | Numbers that your team marks with a disposition you choose | A DynamoDB index, an AWS Lambda function and a change to your flow |

Both methods run in your own AWS account. The index, the function and the flow changes are yours to maintain. They are not part of the ConnectPath stack.

## Block anonymous callers

You need permission to edit and publish flows in Amazon Connect.

1. Sign in to Amazon Connect as an administrator and go to **Routing** > **Flows**.
2. Open the inbound flow that answers your calls.
3. Add a **Check contact attributes** block at the point where you want to check the caller. Right after your opening prompt works well.
4. Open the block and choose the system attribute for the customer's number. Its reference is `$.CustomerEndpoint.Address`.
5. Add two **Equals** conditions, one with the value `Anonymous` and one with the value `anonymous`. The block is case-sensitive.
6. Save the block.
7. Connect the block before it to the new block.
8. Connect both conditions to what you want to happen. For example, use a **Play prompt** block that says "Sorry, we do not accept calls from anonymous numbers", followed by a **Disconnect** block.
9. Connect **No match** to the next step of your normal flow.
10. Save and publish the flow.

Test with a call that hides its number, and with a normal call. If the hidden call gets through, look at the customer number that Amazon Connect recorded for it and add that value as another condition.

## Block numbers by disposition

When an agent or a supervisor gives a contact the disposition you choose, the caller's number is blocked. On the next call, your flow asks a Lambda function whether that number has a contact with that disposition.

You can use it in two ways:

- **One step.** Agents choose the blocking disposition themselves.
- **Two steps.** Agents choose a "please review" disposition. A supervisor reads the notes, then opens the contact in [Activity Search](/activity/) and changes the disposition to the blocking one. The supervisor needs the **Edit Disposition** permission.

### Before you start

- Add the disposition you will use, for example `Blocked`. See [Dispositions](/dispositions/).
- Know your Amazon Connect instance alias.
- Have permission in AWS to change DynamoDB tables, create Lambda functions and IAM policies, and edit your Amazon Connect instance.
- Work in the AWS Region of your Amazon Connect instance.

### Step 1: Create the index

1. In the AWS console, open **DynamoDB** > **Tables**.
2. Open the table named `dextr-` followed by your instance alias.
3. On the **Indexes** tab, choose **Create index**.
4. Enter these values. Names are case-sensitive.

   | Setting | Value |
   |---|---|
   | Partition key | `Disposition` (String) |
   | Sort key | `CustomerEndpoint` (String) |
   | Index name | `Disposition-CustomerEndpoint-index` |
   | Attribute projections | Only keys |

5. Create the index and wait until its status is **Active**.

DynamoDB rejects a record if an indexed attribute in it is empty or is not a string. If you have a test instance, create the index there first. After you create it, make a few calls and check that they still appear in Activity Search with their dispositions. If they don't, delete the index.
{: .notice--warning}

### Step 2: Create the Lambda function

1. Download [blockedCalls.zip](./block-callers/blockedCalls.zip). It contains one file. You can [read the source](./block-callers/index.mjs) first.
2. In the AWS console, open **Lambda** > **Functions** and choose **Create function**.
3. Choose **Author from scratch**.
4. Name the function `blockedCalls` and choose the **Node.js 24.x** runtime. Keep the option that creates a new role with basic Lambda permissions.
5. Create the function.
6. On the **Code** tab, choose **Upload from** > **.zip file** and upload the file you downloaded.
7. Under **Runtime settings**, check that the handler is `index.handler`.

The function uses the AWS SDK that is included in the runtime, so there is nothing else to install.

### Step 3: Give the function access to the index

1. In the function, open **Configuration** > **Permissions** and choose the role name.
2. Add an inline policy with this JSON. Replace `REGION`, `ACCOUNT_ID` and `INSTANCE_ALIAS` with your own values.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "QueryBlockedCallers",
      "Effect": "Allow",
      "Action": "dynamodb:Query",
      "Resource": "arn:aws:dynamodb:REGION:ACCOUNT_ID:table/dextr-INSTANCE_ALIAS/index/Disposition-CustomerEndpoint-index"
    }
  ]
}
```

This policy lets the function query this one index. It cannot read the rest of the table or change anything.

### Step 4: Add the function to Amazon Connect

1. In the AWS console, open **Amazon Connect** and choose your instance.
2. Choose **Flows**.
3. Under **AWS Lambda**, select `blockedCalls` and choose **Add Lambda Function**.

Amazon Connect cannot call the function until you do this.

### Step 5: Update your flow

1. In Amazon Connect, open the inbound flow that answers your calls.
2. Add an **AWS Lambda function** block near the start, and select `blockedCalls`.
3. Add these two function input parameters. Names and values are case-sensitive.

   | Parameter | Value |
   |---|---|
   | `InstanceName` | Your Amazon Connect instance alias |
   | `BlockedDisposition` | The disposition name, exactly as it is in ConnectPath |

4. Set the response validation to **STRING_MAP**.
5. Connect the block's **Success** branch to a **Check contact attributes** block. Check the **External** attribute `response`, with the condition **Equals** `match`.
6. Connect the `match` condition to what a blocked caller should get, for example a **Play prompt** block and then a **Disconnect** block.
7. Connect **No match**, and the Lambda block's **Error** branch, to the next step of your normal flow. If the lookup fails, calls then still get through.
8. Save and publish the flow.

### Test it

1. Call from a test number and give the contact the blocking disposition.
2. Call again from the same number. The call should be blocked.
3. Call from another number. The call should get through.

| Problem | What to check |
|---|---|
| Every call takes the **Error** branch | The function's log in CloudWatch. The usual causes are a wrong instance alias, a missing policy, or an index name that is not exactly `Disposition-CustomerEndpoint-index`. |
| Marked numbers are not blocked | The `BlockedDisposition` value must match the disposition exactly, including upper and lower case. Check that the index is **Active**. |
| The function is not in the list in the flow | Add it to the instance (step 4). |

### Unblock a number

A number stays blocked while any contact from it has the blocking disposition. In Activity Search, find every contact for the number that has it, and change each one to another disposition.
