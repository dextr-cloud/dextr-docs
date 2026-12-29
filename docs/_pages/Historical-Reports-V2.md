---
title: "Historical Reports V2"
permalink: /Historical-Reports-V2/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Historical Reports V2 shows dashboards about your contacts, agent activity and queue metrics inside ConnectPath. The data is stored in your own AWS account, in the same Region as your Amazon Connect instance. Amazon QuickSight displays it.

Historical Reports V2 replaces the earlier Historical Reports (V1), which will be removed in the first release in January 2027.

- To install it, follow [Set up](#set-up).
- If it is already installed, go to [Use](#use).

## Set up

You do this once. The main steps are:

1. Install the data lake.
2. Connect Amazon Connect to its data streams.
3. Sign up for QuickSight and let it read the data.
4. Install Historical Reports V2.
5. Choose who can see each report.

### Before you start

You need:

- **Integration** > **Edit** permission in ConnectPath.
- **General** > **Edit** permission, to choose who can see each report.
- Access to Amazon Connect and Amazon QuickSight in the AWS console, in the account that holds your Amazon Connect instance.
- A **Timezone** set for your instance in **Settings** > **Setup** > **Instance Details**. The dashboards are built in this time zone.

AWS charges you for the services this uses, including QuickSight, Kinesis, S3 and Athena.

### Where to install the integrations

Both integrations are installed in the same place:

1. In the [ConnectPath Admin portal](/admin-portal/), open your instance and choose **Upgrade/Install**.
2. Find the integration under **Integrations** and choose **Install**.

If you don't see the Integrations section there, choose **Deploy** on the card in ConnectPath (**Settings** > **Addons** > **Integrations / Extensions**).

### Step 1: Install the data lake

The data lake collects contact records, agent events and metrics. Install the data lake card first. Historical Reports V2 cannot be installed without it.

The card asks for two Kinesis data stream names: one for contact records and one for agent events.

| Your situation | What to enter |
|---|---|
| Amazon Connect does not stream this data yet | `NA` in **both** fields. The install creates both streams. |
| Amazon Connect already sends each to its own Kinesis data stream | The name of each stream, not the ARN. Both must be in the same AWS account and Region as your instance. |
| Amazon Connect sends data to `dextr-<instance alias>-connectStream` | Contact ConnectPath support before you install. ConnectPath reads its live contact and agent data from this stream, so the change must be planned with a stack update. |

**Do not enter a name in one field and `NA` in the other.** That combination does not install.

Check this before you install: open your instance in the Amazon Connect console, choose **Data streaming**, and see which streams are selected.

Wait until the card shows that the data lake is installed.

### Step 2: Connect Amazon Connect to the streams

> **Do not skip this step.** If you entered `NA`, the install creates the streams but does not connect Amazon Connect to them. Your reports stay empty until you do.

If you entered your own stream names, go to step 3.

1. Open the Amazon Connect console and choose your instance.
2. Choose **Data streaming**.
3. Under **Contact records**, choose **Kinesis Data Stream** and select `connectpath-<instance alias>-CtrStream`.
4. Under **Agent events**, select `connectpath-<instance alias>-AeStream`.
5. Save your changes.

> **If a stream is already selected here, do not replace it.** ConnectPath or another system may read from it. Contact ConnectPath support first.

Data is collected from this point on. Earlier contacts do not appear.

### Step 3: Set up QuickSight

AWS now also calls this product Amazon Quick, so names in the AWS console may differ from the ones here.

1. Open the [QuickSight console](https://quicksight.aws.amazon.com/) in the same Region as your Amazon Connect instance.
2. If it asks you to sign up, follow [Signing up for Amazon QuickSight](https://docs.aws.amazon.com/quicksight/latest/user/signing-up.html). Write down the account name and email address you use.
3. In QuickSight, open **Manage QuickSight** and choose **Security & permissions**.
4. Allow access to **Amazon Athena** and **Amazon S3**.
5. Under Amazon S3, select the buckets whose names start with `connectpath-<instance alias>-datalake`.
6. For the bucket that ends in `-datalake-ar`, also allow writing for the Athena workgroup. Athena saves its query results there.
7. Save your changes.

You can only select the buckets after the data lake is installed.

### Step 4: Install Historical Reports V2

Install the Historical Reports V2 card and fill in these fields:

| Field | What to enter |
|---|---|
| **Email** | An email address for the QuickSight administrator. QuickSight sends its invitation here. |
| **UserName** | The QuickSight administrator's user name. An existing user is reused. Otherwise the install creates one. |
| **AccountName** | Your QuickSight account name |
| **ContactNumber** | A phone number, with the country code |
| **FirstName**, **LastName** | A contact person for the QuickSight account |

If your QuickSight account is not on an Enterprise edition, the install requests an Enterprise subscription with these details. This can change what AWS charges you.

The install takes several minutes, including a planned wait of 5 minutes. You don't need the Athena Views card. That card is for customers who query the data lake with their own reporting tool.

### Step 5: Choose who can see each report

Users need the **Reporting V2** permission to open the page. Set it in **Settings** > **Access Control** > **User Permissions**. See [Permission Groups](/Permission-Groups/).

Then choose the dashboards for each group:

1. Go to **Settings** > **Access Control** > **Historical Reports Permissions**.
2. Under **Please select a security group**, choose a group.
3. Select **Access** for each dashboard the group can open.
4. Choose **Save**.

Until you save a list for a group, its users can open every dashboard. After you save one, dashboards you did not select are greyed out. A dashboard you add later is also greyed out until you select it here.

### Choose how QuickSight charges for viewing

**QuickSight Pricing Mode** is in **Settings** > **Setup** > **Instance Details**. It appears after Historical Reports V2 is installed.

| Option | When to use it |
|---|---|
| **Per Session** | The default. Everyone views dashboards through one read-only QuickSight user. |
| **Prepaid Capacity** | Only if you have bought QuickSight session capacity from AWS. |

## Use

### Open a report

1. Choose **Historical Reporting V2** from the menu.
2. Choose a dashboard to open it. To open it in a new browser tab instead, turn on **Pop Out** first.
3. Use the controls at the top of the dashboard to change what it shows, such as the date range.

To go back to the list, choose the back arrow.

### How current the data is

QuickSight loads new data every 15 minutes. An open dashboard does not update by itself. Go back to the list and open it again to see newer data.

### Print or save as PDF

1. Turn on **Pop Out** and open the dashboard.
2. Use the export option in the dashboard's toolbar.

If this doesn't work, ask your QuickSight administrator to add the web address where you open ConnectPath to the allowed domains in QuickSight.

### Add your own dashboards

You can change a copy of a dashboard, or build a new one, in QuickSight. See [Customizing Historical Reports V2](/Customizing-the-out-of-the-box-Reporting-V2/).

## Maintain

These buttons are on the Historical Reports V2 card in **Settings** > **Addons** > **Integrations / Extensions**. You need **Integration** > **Edit** permission.

### Reload report history

**Reingest** reloads all history from the data lake. Dashboards keep showing the current data until it finishes, which can take a while.

### Re-deploy the dashboards

**Re-Deploy** installs the latest ConnectPath dashboards. Use it when a release note tells you to.

> **Before you choose Re-Deploy:**
>
> - It deletes and recreates the ConnectPath dashboards. **Changes saved over one of them are lost.** Save your own versions under a new name.
> - Dashboards are unavailable for at least 5 minutes.
> - History drops to the last two days until you run a **Reingest**.

1. Choose **Re-Deploy** and confirm.
2. Fill in the same fields as in [step 4](#step-4-install-historical-reports-v2).
3. When the card shows **Deployed**, choose **Reingest** to bring back the full history.

### Uninstall

You cannot uninstall Historical Reports V2 from inside ConnectPath. Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).

Uninstalling the data lake also uninstalls Athena Views and Historical Reports V2. The data in your S3 buckets is kept. Before you uninstall the data lake, make sure Amazon Connect no longer uses the streams it created.

## Troubleshooting

| Problem | What to do |
|---|---|
| Reports are empty | Check [step 2](#step-2-connect-amazon-connect-to-the-streams). Then check that QuickSight can read the data lake buckets, as in [step 3](#step-3-set-up-quicksight). New data can take 15 minutes or more to appear. |
| "Requires Data Lake" | Install the data lake first. |
| "Quicksight subscription is required in your instance's region" | Sign up for QuickSight in the same Region as your Amazon Connect instance, then install again. |
| **Historical Reporting V2** is not in the menu | Check that the card is installed and that the user has the **Reporting V2** permission. |
| A dashboard is greyed out | Select it for the user's group in **Historical Reports Permissions**. |
| Your own dashboard is not in the list | Check its name. See [Name your dashboard](/Customizing-the-out-of-the-box-Reporting-V2/#name-your-dashboard). |
| History shows only the last two days | Choose **Reingest** on the card. |
