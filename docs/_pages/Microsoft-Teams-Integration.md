---
title: "Microsoft Teams Integration"
permalink: /Microsoft-Teams-Integration/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

With the Microsoft Teams integration you can:

- See your Microsoft Teams users in [Team Status](/teamStatus/), with their presence, phone numbers and status message.
- Update an agent's Teams presence when their Amazon Connect status changes.
- Update an agent's Amazon Connect status when their Teams presence changes. This is optional.

ConnectPath matches a Teams user to an agent by email address. The two addresses must be the same.

## Before you start

You need:

- Edit permission for **Integrations** in ConnectPath. See [Permission Groups](/Permission-Groups/).
- A Microsoft Entra administrator who can register an application and grant admin consent.
- One Teams user whose ConnectPath email is the same as their Teams email. This person signs in once for the whole team.

## Step 1: Register an application in Microsoft Entra

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com/) and open **App registrations**.
2. Choose **New registration** and enter a name, such as `ConnectPath Teams`.
3. Under the supported account types, choose the option for your organization only.
4. Under **Redirect URI**, choose the **Web** platform and enter this address. Replace `REGION` with the AWS Region of your ConnectPath instance, such as `us-east-1`.

   ```
   https://REGION.api.dextr.cloud/flex/api/office365/authorization
   ```

5. Choose **Register**.
6. On the **Overview** page, copy the **Application (client) ID** and the **Directory (tenant) ID**.

### Create a client secret

1. Open **Certificates & secrets** and choose **New client secret**.
2. Enter a description, choose when it expires, and choose **Add**.
3. Copy the **Value** now. Microsoft doesn't show it again. Don't copy the **Secret ID**.

The integration stops working when the secret expires. Set yourself a reminder to replace it before then. See [Replace the client secret](#replace-the-client-secret).

### Add permissions

1. Open **API permissions**, choose **Add a permission** and then **Microsoft Graph**.
2. Add these permissions:

   | Type | Permissions |
   |---|---|
   | Delegated | `offline_access`, `User.Read`, `Presence.Read.All` |
   | Application | `User.Read.All`, `Presence.ReadWrite.All` |

3. Choose **Grant admin consent for** your organization, and confirm.

## Step 2: Set up the integration in ConnectPath

1. Go to **Settings** > **Addons** > **Integrations / Extensions**.
2. On the **Microsoft Office 365** card, choose **CONFIGURE**.
3. Fill in the first step:

   | Field | What to enter |
   |---|---|
   | **Name** | A name for the integration |
   | **Client Secret** | The secret **Value** |
   | **Client ID** | The **Application (client) ID** |
   | **Tenant ID** | The **Directory (tenant) ID** |
   | **Services to integrate** | Select **Teams**. Select **SMTP** only if you also [send email through Office 365](/Microsoft-Office-365-OAUTH/). |

4. Choose what each Amazon Connect status sets in Teams.
   - You can choose **Available**, **Away**, **Busy** or **Do not disturb**.
   - These three are fixed: Available sets **Available**, Connected sets **Busy**, and Offline sets **Away**.
5. To let Teams change Amazon Connect statuses, select **Change statuses in Connect from Teams** and choose an Amazon Connect status for each Teams status. To leave this off, clear the checkbox.
6. Save the integration.

If you see "The combination that you selected produce a loop, please change it", two of your choices would keep changing each other. Change one of them and save again.

## Step 3: Sign in to Teams

1. Open **Team Status**.
2. Choose **Teams Login** and sign in with the Teams account whose email matches your ConnectPath email.

One sign-in covers everyone. ConnectPath then renews it automatically. You need to sign in again only if:

- Someone saves the integration again.
- The renewal fails, for example because the client secret expired.

In both cases, the **Teams Login** button comes back in Team Status.

## Use Teams in Team Status

Your Teams users appear in Team Status with their presence. Right-click a user to see their phone numbers and Teams status message. Choose a number to open it in **Engage**.

Changes to the list of users can take up to an hour to appear. ConnectPath gets phone numbers from the business phone in each user's Microsoft profile.

## Replace the client secret

1. Create a new client secret in Microsoft Entra.
2. In ConnectPath, open the integration, enter the new value in **Client Secret** and save. An empty field keeps the saved secret.
3. Open **Team Status** and choose **Teams Login** again.
4. Delete the old secret in Microsoft Entra.

## Turn off the integration

Open the integration, clear **Teams** under **Services to integrate**, and save.

## Troubleshooting

| Problem | What to do |
|---|---|
| "Agent email and Teams user email should be same in order to login." | Sign in with a Teams account whose email is the same as your ConnectPath email. |
| The **Teams Login** button came back | Sign in again. If it comes back once more, check whether the client secret has expired. |
| Microsoft shows a redirect URI error | Check that the address in the app registration has the right Region and is on the **Web** platform. |
| A Teams user is missing from Team Status | Check that the user has a Microsoft license that includes Teams. Then wait an hour for the list to update. |
| An agent's Teams presence doesn't change | Check that the agent's email is the same in Teams and ConnectPath, and that `Presence.ReadWrite.All` has admin consent. |
