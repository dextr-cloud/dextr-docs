---
title: "Uninstall ConnectPath"
permalink: /uninstall/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

> **Deleting an instance permanently deletes ConnectPath data in your AWS account. You cannot undo it.** It deletes the main ConnectPath table, which holds your ConnectPath settings and contact history. It also deletes the daily backups of that table. Copy anything that you need to keep before you start.

This page explains how to remove ConnectPath from one Amazon Connect instance. Your Amazon Connect instance is not deleted.

## Before you delete

Do these steps in order. Some of them need ConnectPath to still have access to your account.

1. **Save your data.** Download the reports and activity that you need. To keep the whole table, export the DynamoDB table `dextr-<alias>` to an S3 bucket of your own, or make an on-demand DynamoDB backup. Do not rely on the backups in the ConnectPath backup vault, `BV_<alias>`. They are deleted.
2. **Uninstall add-on integrations.** Deleting the instance does not remove them. See [Upgrade/Install](/admin-portal/#upgradeinstall).
3. **Revoke support access**, if it is on. Use the **Support access** card on the instance page.
4. **Update your contact flows.** Remove blocks that call ConnectPath Lambda functions, such as `dextr-<alias>-schedule` and `dextr-<alias>-addCallToQueue`. These functions are deleted, and the blocks will then fail.
5. **Turn off data streaming**, or point it to another stream, if it uses `dextr-<alias>-connectStream`. The setting is under **Data streaming** on your instance in the Amazon Connect console.
6. **Write down the bucket name.** In CloudFormation, open the `dextr-<alias>` stack, choose **Resources**, and note the name next to `DextrBucket`. You need it later, and the stack will be gone.
7. **Move your agents.** They cannot sign in to ConnectPath after this.

## Delete the instance

1. Sign in to the [Admin portal](/admin-portal/) and select the instance. Check the alias and the AWS account.
2. On the **Overview** tab, find **Danger zone** and choose **Delete Instance**.
3. Confirm. There is only one confirmation, and deletion starts at once.

The page reports success after about 90 seconds, but the work in your AWS account can take longer. ConnectPath sends an email when the process ends.

## What is deleted and what stays

**Deleted**

- The `dextr-<alias>` stack. This includes the Lambda functions, DynamoDB tables, queues, log groups and event rules, and the Kinesis stream that it created.
- The backups in the vault `BV_<alias>`, and the vault.
- The Lambda functions that ConnectPath created for messaging channels.
- Your users' ConnectPath sign-ins, and ConnectPath's record of the instance.

**Stays in your AWS account**

| Resource | What to do |
| --- | --- |
| The ConnectPath S3 bucket and its files | AWS keeps charging for it. Copy what you need, then empty it and delete it. Versioning is on, so delete all versions. |
| An IAM role with a name that starts with `dextr-<alias>-DextrRole` | Delete it. ConnectPath can use this role until you do. |
| The AWS Backup plan `BackupPlan_dextr-<alias>` and its IAM role | Delete them if they exist. |
| Add-on and support access stacks that you did not remove first | Delete them in CloudFormation. |
| The approved origin `https://go.connectpath.cx` on your Amazon Connect instance | Remove it under **Application integration**. |

## Check that everything is gone

1. In CloudFormation, in the Region of the instance, search for `dextr-<alias>`. If the stack is still there with the status **DELETE_FAILED**, open **Events** to see why, fix the cause, and delete the stack again. The email from ConnectPath can arrive even when the stack was not fully deleted.
2. Search for other stacks with `dextr` or `connectpath` in the name. Keep any that belong to another instance.
3. In AWS Backup, check that the vault `BV_<alias>` is gone. If it is still there, delete its backups and then the vault.
4. In IAM, delete the roles listed above.
5. In S3, empty and delete the bucket.

## Cancel your subscription

Deleting an instance does not cancel your AWS Marketplace subscription. If you no longer use ConnectPath on any instance, cancel it in the AWS Marketplace console, under your subscriptions.

If you deleted your only instance, you sign in to the Admin portal with an [email code](/admin-portal/#sign-in-with-an-email-code) from then on.

## If you deleted an instance by mistake

Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) at once. Do not delete anything else.

When a table with point-in-time recovery is deleted, DynamoDB keeps a system backup of it for 35 days. You may be able to restore the main table from that backup in the DynamoDB console, under **Backups**. This restores the table only. It does not restore ConnectPath.
