---
title: "Users"
permalink: /users/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Add, edit and delete the people who use ConnectPath. Go to **Settings** > **Access Control** > **Add / Remove Users**.

ConnectPath users are Amazon Connect users. When you add or change a user here, the user is also changed in Amazon Connect.

## Before you start

You need the **Users** permission in your [permission group](/Permission-Groups/):

| Permission | Lets you |
| --- | --- |
| View | See the list of users |
| Create | Add users and sync users from Amazon Connect |
| Edit | Change a user |
| Remove | Delete a user |

## Find a user

Type at least three characters of a username, first name or last name in the search box.

## Sync users from Amazon Connect

If you already have users in Amazon Connect, bring them in with one step.

1. Choose **Sync users**.
2. Confirm.
3. Wait for the email that tells you the sync is finished.

To add many users at once, create them in Amazon Connect and then sync. You can also use the [API](/api/).

## Add a user

1. Choose **Add User**.
2. Fill in the form. See [Field reference](#field-reference).
3. Choose **Next**.
4. Check the details under **Review User**. Choose **Previous** to change something.
5. Choose **Submit**.

## Field reference

| Field | Notes |
| --- | --- |
| **First Name**, **Last Name** | The user's name. |
| **Login Name** | Up to 58 characters, or 55 if your instance uses SAML. You cannot change it later. |
| **Email** | Not shown if your instance uses SAML. |
| **Password**, **Verify Password** | At least 8 characters, with an uppercase letter, a lowercase letter and a number. Not shown if your instance uses SAML, or when you edit a user. |
| **Tags** | Up to 50 tags. Each key must be different. A key can have 128 characters and a value 256. |
| **Routing Profile** | The queues and channels the user works in. |
| **Automatically create an Agent Quick Connect** | Lets others transfer contacts to this user. Choose the queues in **Queues to add Quick Connect to**. Shown only when you add a user. |
| **Permission Group** | What the user can see and do in ConnectPath. See [Permission Groups](/Permission-Groups/). |
| **Phone Type** | **Soft Phone** takes calls in the browser. **Desk Phone** sends calls to a phone number, which you must enter. |
| **After Call Work (ACW) Timeout** | How long the user has to finish work after a contact. Set it to 0 for no limit. [Mandatory dispositions](/dispositions/#make-dispositions-mandatory) need 0. |
| **Auto-Accept Call** | Connects calls to the user without a click. |

## Edit a user

1. Choose edit next to the user.
2. Make your changes, then choose **Next**.
3. Check them and choose **Submit**.

Most permission changes apply within a few seconds. If a user doesn't see a change, they can sign out and sign in again.

## Delete a user

1. Choose delete next to the user.
2. Confirm.

ConnectPath deletes the user in the background and sends you an email when it is finished.

## Related pages

- [Change Your Routing Profile](/Routing-Profile-Management/)
- [Permission Groups](/Permission-Groups/)
- [Team Status](/teamStatus/)
