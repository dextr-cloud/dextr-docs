---
title: "Proactive Outbound Engagement"
permalink: /proactive-outbound-engagement/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Proactive Outbound Engagement calls a list of customers for you. It places each call through your Amazon Connect contact flow and queue, at a pace set by how many agents are available, and records the result.

It runs in your own AWS account. It is separate from Amazon Connect outbound campaigns. In the ConnectPath menu and permissions it is called **Proactive Outreach**.

> **Read this before you load customers**
>
> - **A CSV upload replaces the campaign's customers and starts the campaign.**
> - **Simulation mode is on for every new campaign.** No real calls are placed until you turn it off.
> - **Customers with no time zone data are never called.**
> - **Customer records are deleted after each day's campaign hours end**, unless you turn on **Keep customer data after the campaign ends**.

You are responsible for having consent to call each customer and for following the calling-hour rules that apply to them.

## Before you start

You need:

- Proactive Outbound Engagement enabled for your instance. Contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) to ask for it.
- An Amazon Connect contact flow for outbound calls.
- A queue with agents to take the calls.
- At least one phone number claimed in your Amazon Connect instance.
- Contact records going to the Kinesis stream `dextr-<instance alias>-connectStream`. Call results are read from it. To check, open your instance in the Amazon Connect console and choose **Data streaming**. If contact records go to a different stream, tell ConnectPath support before you install.

### Permissions

Set these in **Settings** > **Access Control** > **User Permissions**, on the **Proactive Outreach** row.

| Permission | Allows |
|---|---|
| **View** | Open the page and see every tab |
| **Create** | Add campaigns, customers and list records, and upload a CSV |
| **Edit** | Start, pause, resume and stop campaigns, edit records, sync phone numbers, test rotation, and call a customer from the page |
| **Remove** | Delete campaigns, customers, lists and list records |

To change the settings under **Configure**, you need **Integration** > **Edit**.

Some buttons appear even when you don't have the permission. The action is refused when you choose it.

## Install and configure

1. In the [ConnectPath Admin portal](/admin-portal/), open your instance and choose **Upgrade/Install**.
2. Under **Integrations**, find **Proactive Outbound Engagement** and choose **Install**. If you don't see the Integrations section there, choose **Deploy** on the card in ConnectPath (**Settings** > **Addons** > **Integrations / Extensions**).
3. For **Integration**, choose `connectpath`.
4. Wait until the card shows that it is installed.
5. In ConnectPath, go to **Settings** > **Addons** > **Integrations / Extensions** and choose **Configure** on the card.
6. Fill in the settings below and choose **Save**. They apply at once.

| Setting | What it does |
|---|---|
| **Disposition webhook URL** | Optional. An HTTPS address that receives the result of each call. See [Send results to another system](#send-results-to-another-system). |
| **Default outbound contact flow ID** | The contact flow used when a campaign doesn't choose its own. Enter the ID, not the name. |
| **Default outbound queue ID** | The queue used when a campaign doesn't choose its own. Enter the ID, not the name. |

## Sync your phone numbers

Do this before you create a campaign that rotates its caller ID.

1. Open **Proactive Outreach** from the menu and choose the **Phones** tab.
2. Choose **Sync from Connect**.

A campaign that rotates numbers uses the least recently used number for each call. Every synced number is included. **Test rotation** shows the next number and marks it as used.

## Create a campaign

1. On the **Campaigns** tab, choose **Create**.
2. Fill in the form.
3. Leave **Simulation mode** on until you have tested the campaign.
4. Choose **Save**.

| Section | Field | Default | What to know |
|---|---|---|---|
| **Campaign** | **Campaign name** | None | Must be unique and cannot start with `#`. You cannot change it later. |
| | **Simulation mode** | On | Runs the campaign with made-up results and places no real calls. |
| **Routing** | **Contact flow** | The default from **Configure** | The flow each call runs through. |
| | **Queue** | The default from **Configure** | The queue whose available agents set the pace. |
| **Caller ID** | **Rotate through synced numbers** or **Use one number** | Rotate | One number must be in E.164 format, such as `+15550001111`, and claimed in your instance. |
| **Pacing** | **Calls per available agent** | 1 | 0.1 to 10. |
| | **Maximum attempts per customer** | 3 | 1 to 20. |
| **Campaign hours** | **Start**, **End** | 08:00 to 21:00 | Whole hours, in the campaign time zone. |
| | **Campaign time zone** | Your browser's time zone | Follows daylight saving time. |
| | **Days** | Monday to Friday | Choose at least one. |
| **Customer calling hours** | **Start**, **End** | 08:00 to 21:00 | Whole hours, in each customer's own time zone. |
| **Advanced** | **Keep customer data after the campaign ends** | Off | Turn this on for any campaign that runs for more than one day. See [What happens to customer data](#what-happens-to-customer-data). |

Leave **Amazon Connect instance ID** as it is and **Customer table name** empty.

**A new campaign starts by itself.** If you save it during its campaign hours, it starts within about a minute. Otherwise it starts at the next start time. To hold it, wait until it shows **Running**, then choose **Pause** or **Stop**.

## Load customers

### Prepare the CSV

The first row must be column headers. Headers are case-sensitive unless noted.

| Column | Required | What to enter |
|---|---|---|
| `PhoneNumber` | Yes | The full number with `+` and the country code, such as `+15551234567`. `phoneNumber`, `Phone` and `phone` also work. |
| A ZIP code column | One of these two | A US ZIP code. The header must contain `zip` or `postal`, in any case. |
| `timezone` | One of these two | A time zone name, such as `America/New_York`. |
| `FirstName`, `LastName`, `Email` | No | Shown on the **Customers** tab. |
| `DoNotCallExpire` | No | A date in the form `YYYY-MM-DD`. The customer is not called up to and including that date, in UTC. |
| Anything else | No | Passed to the call as a contact attribute with the same name. |

Use only letters, numbers, hyphens and underscores in headers. Amazon Connect does not accept other characters in attribute names.

**ZIP code or time zone?** ConnectPath estimates the time zone from the first digits of the ZIP code. In some states the estimate is an hour or more off, so a call could fall outside the hours you set. When you need the exact time zone:

- Use a `timezone` column, and leave out any ZIP or postal code column. A ZIP code takes priority over `timezone`.
- Or set narrower **Customer calling hours**.

For customers outside the United States, always use `timezone` and leave out postal codes. ConnectPath reads every postal code as a US ZIP code.

### Upload it

> **Warning:** the upload replaces every customer already in the campaign and starts the campaign. If **Simulation mode** is off and the campaign is within its hours, real calls begin.

1. On the **Customers** tab, find **Import customers from CSV**.
2. Choose the campaign.
3. Choose **Choose CSV file** and select your file.
4. Choose **Upload CSV** and confirm.

New records can take a minute to appear. An upload does not start a campaign that someone paused or stopped. Only one upload can run at a time for each campaign.

### Add one customer

**Create** on the **Customers** tab adds a single customer. The form has no ZIP code or time zone field, so **the campaign never calls a customer you add this way**. Use a CSV for customers the campaign should call. You can still call them yourself with [click-to-call](#call-a-customer-yourself).

### Work with lists

The **Lists** tab shows records grouped by list. Choose a list to see its totals, filter it by campaign, edit its records or delete it.

**Add record** adds a customer to the list you chose. Enter a **Postal code**, or the customer is never called. **Adding a record also starts its campaign**, unless someone paused or stopped it.

You cannot create a new list on this tab. If no lists appear, use a CSV.

## Test, then go live

1. Create the campaign with **Simulation mode** on.
2. Upload your CSV.
3. Make sure an agent is available in the queue. Simulated calls follow the same pacing as real ones.
4. On the **History** tab, check that calls appear with the **Simulated** tag. Simulation mode makes up the results, including some errors.
5. Before you go live, place a real test. Use a separate campaign with only your own number in it.
6. When you are ready, edit the campaign, turn off **Simulation mode** and choose **Save**.

**If the campaign is running, real calls can begin within a minute of that save.** Simulated calls don't count as attempts, so every customer can still be called.

## Run a campaign

| Button | What it does |
|---|---|
| **Start** | Starts the campaign. It only calls during campaign hours. |
| **Pause** | Stops new calls. The campaign stays paused until you choose **Resume**. |
| **Resume** | Continues where it left off. |
| **Stop** | Stops new calls. The campaign does not restart by itself. |

The status is **Running**, **Paused**, **Stopped** or **Completed**. The page refreshes every 30 seconds.

How calls are placed:

- Each minute, ConnectPath multiplies the available agents by **Calls per available agent**, then subtracts calls in progress. It places up to that many calls, and never more than 30 a minute for each campaign.
- Each phone number is called at most once a day by your campaigns, in the customer's time zone.
- A customer who doesn't answer, or whose voicemail answers, is tried again on a later day until the maximum is reached. This needs **Keep customer data after the campaign ends** to be on.
- At the end of campaign hours the campaign stops, with the reason `SCHEDULE_ENDED`. It restarts at the next start time.
- When nobody is left to call, the campaign is **Completed**, with the reason `LIST_EXHAUSTED`. Upload a new CSV to run it again.

## Call a customer yourself

Choose the phone icon on a customer or list record. The call goes through your own softphone and counts as an attempt.

You need the **Edit** permission, a signed-in softphone and no other active call. The record must belong to a campaign.

**Click-to-call does not check anything for you.** It ignores calling hours, `DoNotCallExpire`, the maximum attempts and **Simulation mode**.

## See results

- **Campaign details:** choose a campaign's name to see its totals and a breakdown by **Disposition**, **Answering machine**, **Attempts** and **Disconnect reason**.
- **History:** one row for each attempt, newest first. You can filter by campaign and result, or search. It shows the 5,000 most recent attempts. Choose a campaign to see the 5,000 most recent for that campaign.
- **Audit:** every change a user made, with the time, user, source IP address and outcome. Entries cannot be edited or deleted. CSV contents are not stored.

### Send results to another system

If you set a **Disposition webhook URL**, ConnectPath sends a `POST` request with a JSON body after each real call.

| Field | Contents |
|---|---|
| `contactId` | The Amazon Connect contact ID |
| `configName` | The campaign name |
| `phoneNumber` | The customer's number |
| `disposition` | The result, such as `HUMAN_ANSWERED`, `ANSWERING_MACHINE` or `NO_ANSWER` |
| `amdStatus` | The answering machine result, or `null` |
| `disconnectReason` | Why the call ended, or `null` |
| `callerId` | The number the customer saw |
| `durationSeconds` | Talk time in seconds, or `null` |

Each request has an `Idempotency-Key` header. The same result can arrive more than once, so use the key to ignore repeats. Simulated calls are never sent.

## What happens to customer data

With **Keep customer data after the campaign ends** off, ConnectPath deletes the campaign's customers and list records:

- After campaign hours end for the day. They are deleted when the next day begins in the campaign time zone, **including customers who have not been called yet**.
- After the campaign is completed. They are deleted when the next day begins in the campaign time zone, or after 24 hours if that is sooner.

Records in a campaign that you paused, or stopped with **Stop**, are kept. Call history is always kept.

**Turn the setting on for any campaign that needs more than one day**, or that should try customers again.

Deleting a campaign does not delete its customers or list records. To remove its customers, filter the **Customers** tab by campaign and choose **Delete all for campaign**. Do this before you delete the campaign, because the filter lists only existing campaigns.

If you remove the integration, its campaigns, customers, lists and synced phone numbers are deleted. The call log table stays in your AWS account. If you install again, a new, empty call log is created.

## Troubleshooting

| Problem | What to check |
|---|---|
| **Proactive Outreach** is not in the menu | The feature is enabled for your instance, the card is installed, and you have the **View** permission. |
| The campaign runs but no real calls are placed | **Simulation mode** is off. An agent is available in the campaign's queue. The campaign or **Configure** has a queue and a contact flow. |
| Some customers are never called | They have a ZIP code or a valid `timezone`. It is within **Customer calling hours** where they are. They have not been called today or reached the maximum attempts. `DoNotCallExpire` has passed. |
| You fixed a time zone but the customer is still not called | Upload a corrected CSV. A customer skipped for missing time zone data is not tried again. |
| Customers disappeared overnight | Turn on **Keep customer data after the campaign ends**, then upload the CSV again. |
| Rotation doesn't work | Choose **Sync from Connect** on the **Phones** tab. |
| "Create the campaign before uploading a CSV." | The campaign was deleted. Create it, then upload. |
| "Another CSV upload for this campaign is still running. Try again when it finishes." | Wait for the first upload to finish. |
| "Sign in to the softphone to place calls." | Sign in to the ConnectPath softphone, then try again. |
| "Finish your current call before starting another." | End your current call first. |
