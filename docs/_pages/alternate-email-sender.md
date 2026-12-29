---
title: "Alternate Email Sender"
permalink: /alternate-email-sender/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Alternate email senders are extra **From** addresses that agents can choose when they send an email. For example, an agent can reply from `billing@example.com` instead of your default address.

## Before you start

You need:

- **General** > **Edit** permission in ConnectPath.
- A working email channel. To set one up, see [E-Mail Wizard](/E-Mail-Wizard/).
- A default email channel. If you have one email channel, ConnectPath uses it. If you have more than one, choose the default in **Settings** > **Setup** > **Instance Details**, under **Outbound Channels** > **Default Email**.
- Permission from your email provider to send from each address.

| Provider | What to set up first |
|---|---|
| Amazon SES | Verify the address, or its whole domain, in the AWS Region your email channel uses. |
| Microsoft Office 365 | The address must be a mailbox in your Microsoft tenant. ConnectPath sends the message as that mailbox. |
| Google Workspace | Allow the Google account in your integration to send as the address. |

ConnectPath does not check any of this when you save an address. If the provider does not allow it, the email fails when an agent sends it.

## Add an address

1. Go to **Settings** > **Setup** > **Instance Details**.
2. Find **Alternate Email Sender** and choose **Add new**.
3. Enter the address in one of these forms:
   - The part before the @, such as `billing`. ConnectPath adds the domain of your default email channel.
   - A full address, such as `billing@example.com`. ConnectPath uses it as you typed it.
4. Choose **Save**. The address appears in the list.
5. Send a test email from the address before you tell agents about it.

Check the spelling before you save. ConnectPath does not check the format or look for duplicates.

To change an address, delete it and add it again. **Delete** removes the address at once, without asking you to confirm.

If you entered only the part before the @, the full address follows your default email channel. If you change the default channel, check the list again.

## Choose a sender

1. Start a new email, or choose **Reply**, **Reply All**, **Forward** or **Fork Thread** on an email.
2. In **From**, choose the address. Your usual address is listed first, marked **(default)**.
3. Write and send the email.

The choice applies to that email only. The next one starts with the default again.

## Good to know

- Every agent who can send email sees every address. You cannot limit an address to a queue or permission group.
- The automatic initial and final responses of an email channel do not use alternate addresses.
- Customers reply to the address the email came from. To receive those replies in ConnectPath, forward that mailbox to your email channel's inbound address.

## Troubleshooting

| Problem | What to do |
|---|---|
| "Please configure a webhook or select a default email domain" | Set up an email channel. If you have more than one, choose a **Default Email** under **Outbound Channels**. |
| Agents don't see **From** | Add at least one address. The field is hidden until you do. |
| An email fails to send from one address only | Check that your provider allows that address, and that it is spelled correctly in the list. |
| Replies don't reach ConnectPath | Check that the mailbox forwards to your email channel's inbound address. |

If you still need help, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
