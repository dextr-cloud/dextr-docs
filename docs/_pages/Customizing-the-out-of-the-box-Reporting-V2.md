---
title: "Customizing Historical Reports V2"
permalink: /Customizing-the-out-of-the-box-Reporting-V2/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

You can copy a ConnectPath dashboard, change the copy in Amazon QuickSight, and show it in ConnectPath next to the originals.

> **Always save your changes as a new dashboard.** Re-deploying Historical Reports V2 deletes and recreates the ConnectPath dashboards. Changes saved over one of them are lost.

## Before you start

You need:

- [Historical Reports V2](/Historical-Reports-V2/) installed.
- A QuickSight user who is an administrator.
- **General** > **Edit** permission in ConnectPath, to give your users access.

AWS changes the QuickSight console from time to time, so labels may differ slightly from the ones here.

## Name your dashboard

ConnectPath finds your dashboards by name. Use this format:

`<instance alias>-connectpath-<name>`

For example, if your instance alias is `example-co`, name the dashboard `example-co-connectpath-weekly-summary`. It appears in ConnectPath as `connectpath-weekly-summary`.

**If the name does not contain your instance alias, the dashboard does not appear in ConnectPath.**

## Get access to the ConnectPath dashboards

At first, the ConnectPath dashboards are not shared with your own QuickSight user.

1. Sign in to QuickSight as an administrator, in the same Region as your Amazon Connect instance.
2. Open the menu for your user at the top right and choose **Manage QuickSight**.
3. Choose **Manage assets**, then **Dashboards**.
4. Select the dashboards whose names start with your instance alias.
5. Choose **Share**, enter your user name, and choose **Share** again.
6. Go back to the QuickSight home page, choose **Dashboards**, and open the dashboard you want to copy.
7. Choose the share icon at the top right, then **Share dashboard**.
8. Find your user and turn on **Allow "save as"**. Choose **Confirm**.

## Make your copy

1. Wait a minute, then refresh the dashboard. A **Save as** option appears at the top right.
2. Choose it. You are now prompted to save the dashboard as an analysis. Enter a name and save it.
3. Make your changes in the analysis.
4. Publish the analysis as a **new** dashboard. Do not replace an existing one.
5. Enter a name in the format in [Name your dashboard](#name-your-dashboard), and publish it.

AWS describes these steps in [Copying a dashboard](https://docs.aws.amazon.com/quick/latest/userguide/copying-a-dashboard.html).

## Share it with ConnectPath

With **Per Session** pricing, which is the default, ConnectPath opens every dashboard as one read-only QuickSight user. Your new dashboard must be shared with that user.

1. In ConnectPath, go to **Settings** > **Setup** > **Instance Details** and find **QuickSight Readonly User ID**. It looks like `connectpath_<instance alias>_view_user`.
2. In QuickSight, open your new dashboard and choose **Share dashboard**.
3. Add that user as a viewer.

You don't need this step with **Prepaid Capacity** pricing.

## Give your users access

1. In ConnectPath, go to **Settings** > **Access Control** > **Historical Reports Permissions**.
2. Choose a group and select **Access** for the new dashboard.
3. Choose **Save**, and repeat for each group that needs it.
4. Open **Historical Reporting V2** from the menu and check that the dashboard opens.

## Troubleshooting

| Problem | What to check |
|---|---|
| The dashboard is not in the list | Its name contains your instance alias, exactly as it appears in the ConnectPath dashboard names. |
| The dashboard is greyed out | It is selected for the user's group in **Historical Reports Permissions**. |
| The dashboard is listed but does not open | It is shared with the read-only user. See [Share it with ConnectPath](#share-it-with-connectpath). |
| There is no **Save as** option | **Allow "save as"** is on for your user. Wait a minute and refresh. |

If you still need help, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
