---
title: "ConnectPath Admin portal"
permalink: /admin-portal/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use the ConnectPath Admin portal to add instances, update the ConnectPath stack, see usage and choose who gets notices. It is separate from the ConnectPath app that your agents use, and it has its own sign-in. There are no passwords.

Open it at [https://go.connectpath.cx/admin/](https://go.connectpath.cx/admin/). In the ConnectPath app you can also choose **Open ConnectPath Admin**, in the **Settings** header or on the user card on the home page. The link in **Settings** fills in your instance for you.

## Which sign-in to use

| Your account | Sign in with |
| --- | --- |
| At least one instance has finished onboarding | Your AWS account |
| No instance has finished onboarding yet | An email code |

Both sessions last one hour and cannot be extended. Sign in again when yours ends.

## Sign in with your AWS account

You prove that you control the AWS account by adding a one-time tag to your Amazon Connect instance.

**You need** access to the AWS account that owns the instance, with permission for `connect:TagResource`. The AWS CLI command may also need `connect:ListInstances`.

1. Open the [Admin portal](https://go.connectpath.cx/admin/).
2. Enter your **Instance alias**, or paste your Connect URL, such as `https://your-alias.my.connect.aws`. Choose **Continue**.
3. Add the tag shown on the page to your Amazon Connect instance. The key is `connectpath-login`. The value is a code that is new each time. Use one of these ways:
   - **AWS console:** open the instance in the Amazon Connect console, go to **Tags**, choose **Add tag**, enter the key and value, and save.
   - **AWS CLI:** copy the command from the page and run it. It checks that the instance is in the AWS account you are signed in to before it adds the tag.
4. Return to the page and choose **I've added the tag**.

After you are signed in, you can remove the tag.

The request is valid for 15 minutes and allows 10 tries. ConnectPath emails a sign-in notice to your business contact and notification emails each time someone signs in this way.

> **Limit who can tag your Amazon Connect instance.** Anyone who can add this tag can sign in to the Admin portal and manage your instances. Give `connect:TagResource` only to people who should have that access. If you get a sign-in notice that you did not expect, review who has access to the AWS account and contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).

## Sign in with an email code

Use this only until your account is connected to AWS. That happens when your first instance finishes onboarding.

1. On the sign-in page, choose **Haven't connected AWS yet? Email me a sign-in code**.
2. Enter your **Notification email** and choose **Send code**.
3. Enter the 6-digit code and choose **Sign in**.

- The code works for 10 minutes and allows 5 tries.
- You can ask for a new code after 60 seconds, and up to 3 codes in 15 minutes.
- Only addresses under **Notification emails** in your account can receive a code. The business contact cannot, unless it is also listed there.

The page shows the same message whether or not the address can receive a code. If no email arrives, check the address and your spam folder. If your account is already connected, sign in with your AWS account.

## Sign-in errors

| Message | What to do |
| --- | --- |
| No instance was found for that alias. | Check the spelling, including capital letters. Use the alias from your Connect URL. If more than one AWS account uses the same alias, start from **Open ConnectPath Admin** in ConnectPath **Settings**. |
| AWS account sign-in is not available for this instance. Contact ConnectPath support. | If you have not finished onboarding any instance, use an email code. Otherwise contact ConnectPath support. |
| Tag not found yet. Check the key and value, then try again. | Check that the tag is on the right instance and that the key and value match the page. Then choose **I've added the tag** again. |
| This request expired or is no longer valid. Start again. | More than 15 minutes passed, or there were too many tries. Start again and use the new code. |
| Too many sign-in attempts right now. Try again in a moment. | Wait a moment, then try again. |
| That code is invalid or has expired. | Check the code, or choose **Send a new code**. |

If the AWS CLI command says that you are not signed in to the right AWS account, or finds no instance, switch to the account that owns the instance and run it again.

## Instances

The **Instances** page opens after you sign in. It lists the active instances in your account. Search the list, or select a row to open the instance.

| Column | Shows |
| --- | --- |
| **Instance** | Alias and Connect URL |
| **AWS account**, **Region** | Where the instance runs |
| **Plan** | Your plan, with the days left in a trial |
| **Status** | The state of the instance |
| **Support**, **Expanded** | Whether each type of support access is on |
| **Geo** | Whether geolocation tracking is on |

- **Open** starts the ConnectPath app for that instance.
- **Add instance** starts [onboarding](/onboarding/) for another instance.

## Instance page

Select an instance to see its page. **Open in ConnectPath** starts the app. The page has three tabs.

### Overview

| Card | What it is for |
| --- | --- |
| **Overview** | IDs, AWS account, Region, login URL and onboarding state |
| **Deployment** | Whether the ConnectPath stack is up to date |
| **Automatic updates** | When stack updates install. See [Update your ConnectPath stack](/update-stack/). |
| **CCP logs** | Send softphone logs to CloudWatch in your AWS account. See [CCP logs in your AWS account](/ccp-logs/). |
| **Usage** | Users by security profile, and this month's metered usage, with a list per agent |
| **Connect inventory** | Queues, contact flows, phone numbers, integrations and users that ConnectPath has read from the instance |
| **Tenant configuration** | Company, sign-in and time zone settings from onboarding. Read-only here. |
| **Settings** | Trial days remaining |
| **Support access** | Grant or revoke support access |
| **Danger zone** | Delete the instance. Read [Uninstall ConnectPath](/uninstall/) first. |

You can grant and revoke support access on the **Support access** card.

To change a value under **Tenant configuration**, such as the SAML login URL, contact ConnectPath support.

### Upgrade/Install

- The **Stack** card updates the ConnectPath stack. See [Update your ConnectPath stack](/update-stack/).
- The **Integrations** section installs, updates and uninstalls add-on integrations. If you don't see the Integrations section there, choose **Deploy** on the card in ConnectPath (**Settings > Addons > Integrations / Extensions**).

To install an integration:

1. Find the integration. Choose **Show setup guide**, if it is offered, and complete anything it asks for first.
2. Choose **Install**.
3. Fill in the fields, if there are any, and submit the form.
4. Wait. An install can take several minutes. The page updates when it finishes.

An integration that has a newer version shows **Outdated**. Choose **Update**, or **Run again** if that is the button shown. If an install failed, read the message on the card, fix the cause, and choose **Retry install**.

To remove an integration, choose **Uninstall**, read the warning, and confirm. Some integrations must be removed before others. The card tells you when that applies.

### Usage history

Agent hours by month, with a CSV download. See [Usage history](/usage-history/).

## Account Profile

Choose **Account Profile** in the left menu. The page is titled **Edit Profile**.

| Section | What it does | How it saves |
| --- | --- | --- |
| **Business contact** | The person we contact about the account. Always gets account and deployment notices. Cannot receive sign-in codes. | **Save Profile** |
| **Notification emails** | Up to 10 more addresses that get the same notices. Can receive sign-in codes until your account is connected to AWS. | Right away, when you choose **Add** or **Remove** |
| **Company** | Company name, address, website and partner. Used on invoices and shown to your agents. | **Save Profile** |

**Company name** and the business contact **Email** are required.

Until your account is connected to AWS, you cannot remove the last notification email, because you need it to sign in. During that time, anyone who can read one of these mailboxes can manage your account. Check each address before you add it.

### Emails we send

The business contact and all notification emails receive a message when:

- someone signs in to the Admin portal with your AWS account
- an instance is transferred to another ConnectPath account
- a stack update finishes or fails
- support access is granted, or expanded support access is revoked
- an instance is deleted from ConnectPath

Sign-in codes go only to the address that asked for one.

Use a shared mailbox or more than one address, so that notices still arrive when someone leaves.
