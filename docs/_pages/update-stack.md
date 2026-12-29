---
title: "Update your ConnectPath stack"
permalink: /update-stack/
redirect_from:
  - /update-lambda/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Your ConnectPath stack is the set of AWS resources that ConnectPath runs in your own AWS account. It is a CloudFormation stack named `dextr-<alias>`, where `<alias>` is your Amazon Connect instance alias. For what it contains, see [ConnectPath Architecture](/architecture/).

New versions of the ConnectPath web app reach everyone without any action from you. The stack is separate, and is updated in one of three ways:

- You update it from the Admin portal.
- It updates itself during a monthly window.
- ConnectPath updates it for you.

> **Do not change the Lambda functions by hand.** Earlier instructions asked customers to change the Lambda runtime to a newer version of Node.js. That no longer applies. The functions in the current stack do not use Node.js, and changing their runtime stops them from working. If AWS emails you about an old runtime on a function in the `dextr-<alias>` stack, update the stack. If the function is not in that stack, contact ConnectPath support.

## Update the stack yourself

You need access to the [ConnectPath Admin portal](/admin-portal/).

1. Sign in to the [Admin portal](https://go.connectpath.cx/admin/) and open the instance.
2. Open the **Upgrade/Install** tab.
3. On the **Stack** card, choose **Update Stack**, then confirm.
4. Wait for the update to finish. You can leave the page open. It checks progress and tells you when the update is done.

ConnectPath also emails the result to your business contact and to your notification emails. If the update failed, the email includes the reason.

If the card says **This instance is on the latest stack.**, there is no update to start and the button is not shown.

After an update, check that [Live Look](/update-live-look/) shows a test call in queue, and that the **Amazon Connect Event Streams** card under **Settings > Addons > Integrations / Extensions** shows recent events.

## Choose the automatic update window

A stack that includes the ConnectPath updater can install updates by itself. Older stacks do not include it. Update the stack once from the **Stack** card to add it.

Updates install once a month, during a 4-hour window. If you do not save a window, the instance follows the default: the 2nd Tuesday of the month, starting at 02:00 in the instance's time zone. The default can change. A window that you save does not.

1. In the Admin portal, open the instance and stay on the **Overview** tab.
2. Find the **Automatic updates** card.
3. Set **Week**, **Day**, **Start time**, and **Time zone**.
4. Choose **Save**. To keep the default as your own fixed window, choose **Keep this window** instead.

The card shows **Default window** or **Custom window**, so you can see which one applies.

**Critical updates** do not wait for the window. They install within one hour of release.

### Production environments

If you have more than one instance in the same AWS account, select **Production environment** on your production instance and choose **Save**. Non-critical updates then install there only after every non-production environment in your account has the same version. This gives you time to test.

A non-production environment does not hold production back if:

- it has not reported to ConnectPath for 45 days, or
- it tried to install that version and stopped trying.

### Check the update status

The **Automatic updates** card shows:

| Field | Meaning |
| --- | --- |
| **Installed version** | The version running in your account. **Not reported** means the stack has not sent its version to ConnectPath. |
| **Pending version** | A newer version that is waiting to install. It is marked **Critical** when it does not wait for the window. |
| **Next window** | When the next update window starts. |
| **Blocked by** | The non-production environments that must install the version first. |
| **Waiting because** | Why the update has not installed yet, for example because it is outside the update window. |
| **Last update failed** | The error from the last attempt. |

## Updates made by ConnectPath

ConnectPath has started updating the stacks in customer accounts.

- **If you update within 14 days of each release**, ConnectPath skips your instance.
- **If you prefer to do the update yourself**, you can opt out. Email [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) with the date by which you will update the instance.

See the [release notes](/release-notes/) for release dates.

## If an update fails

The updater tries each version up to three times, then waits for a newer version.

1. Read the reason in the failure email, or under **Last update failed** on the **Automatic updates** card.
2. In the AWS console, open **CloudFormation** in the same Region as your Amazon Connect instance, and look at the events of the `dextr-<alias>` stack.
3. If the **Stack** card shows **Update Stack**, wait a few minutes and try again.
4. If it still fails, contact ConnectPath support. Include the instance alias and the reason.

If the stack status in CloudFormation is `UPDATE_ROLLBACK_FAILED`, `ROLLBACK_FAILED`, or `DELETE_FAILED`, the updater does not try again until the stack is repaired. Contact ConnectPath support.
