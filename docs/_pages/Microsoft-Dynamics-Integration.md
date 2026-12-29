---
title: "Microsoft Dynamics Integration"
permalink: /Microsoft-Dynamics-Integration/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

This integration connects ConnectPath contacts to Microsoft Dynamics 365. For each contact, ConnectPath can:

- Find a record in Dynamics, or create one, when the contact starts.
- Open that record for the agent.
- Update the record when the contact ends.
- Add links to the recording and the analysis, or the transcript text.

It works with every channel, inbound and outbound. ConnectPath doesn't send contacts that were missed, rejected or abandoned.

To only open a Dynamics page for the agent, you can use a [CRM Integration](/CRM-Integration/) instead.

## Before you start

You need:

- Edit permission for **Integrations** in ConnectPath. See [Permission Groups](/Permission-Groups/).
- A Microsoft Entra administrator who can register an application and grant admin consent.
- An administrator of your Dynamics environment.
- Someone who knows the Dynamics tables and columns you want to use.
- For recordings: access to the AWS account that has your Amazon Connect recordings.

Set this up in a Dynamics test environment first if you have one.

## Step 1: Register an application in Microsoft Entra

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com/) and open **App registrations**.
2. Choose **New registration**, enter a name such as `ConnectPath Dynamics`, and choose **Register**. You don't need a redirect URI.
3. On the **Overview** page, copy the **Application (client) ID** and the **Directory (tenant) ID**.
4. Open **Certificates & secrets**, choose **New client secret**, and add one. Copy the **Value** now, because Microsoft doesn't show it again.
5. Open **API permissions**, choose **Add a permission** and then **Dynamics CRM**. Add `user_impersonation`.
6. Choose **Grant admin consent for** your organization, and confirm.

The integration stops working when the secret expires. Set yourself a reminder to replace it before then.

## Step 2: Give the application access to Dynamics

1. Sign in to the [Power Platform admin center](https://admin.powerplatform.microsoft.com/) and open your environment.
2. Open the environment's settings and go to **Users + permissions** > **Application users**.
3. Choose **New app user** and add the application you registered.
4. Choose the business unit.
5. Give it a security role that can read, create and update only the tables you plan to use.

## Step 3: Add recordings (optional)

Skip this step if you don't need recordings, analysis or transcripts in Dynamics.

1. Find the bucket name. In the AWS console, open **Amazon Connect**, choose your instance, open **Data storage**, and look at **Call recordings**. Use only the bucket name, not the folder path.
2. In the AWS console, open **S3** and choose the bucket. On the **Properties** tab, find **Event notifications** > **Amazon EventBridge** and turn it on.
3. In the [Admin portal](/admin-portal/), open your instance and choose **Upgrade/Install**. Deploy **Microsoft Dynamics recordings** and enter the bucket name. If you don't see the Integrations section there, choose **Deploy** on the card in ConnectPath (**Settings** > **Addons** > **Integrations / Extensions**).

## Step 4: Set up the integration in ConnectPath

1. Go to **Settings** > **Addons** > **Integrations / Extensions**.
2. On the **Microsoft Office Dynamics** card, choose **CONFIGURE**.
3. Fill in the six steps, then choose **Submit**.

| Step | When it runs | What it is for |
|---|---|---|
| 1. **Basic Configuration** | | The connection to Dynamics |
| 2. **Contact Initiated** | When a contact starts | Find or create a record |
| 3. **Contact Initiated** | Right after step 2 | A second request, if you need one |
| 4. **Open URL for Agent** | When the agent handles the contact | Open the record |
| 5. **Contact Cleared** | When the contact ends | Update the record |
| 6. **Recordings Ready** | When a recording or an analysis is ready | Add the recording to the record |

Steps 3 and 4 run only if step 2 is active.

### Basic Configuration

| Field | What to enter |
|---|---|
| **Name** | A name for the integration |
| **Uri** | The address of your Dynamics environment, such as `https://yourorg.crm.dynamics.com`. Don't add a slash at the end. |
| **Version** | The Dynamics Web API version, such as `9.2`. Don't add a "v". |
| **AppId** | The ID of the Dynamics app to open for the agent. It is in the address after `appid=` when you open the app. |
| **TenantId** | The **Directory (tenant) ID** from step 1 |
| **ClientId** | The **Application (client) ID** from step 1 |
| **ClientSecret** | The secret **Value**. When you edit the integration later, leave it empty to keep the saved secret. |
| **Scope** | Your **Uri** followed by `/.default`, such as `https://yourorg.crm.dynamics.com/.default` |
| **Recording Bucket Name** | The bucket name from step 3 |

### Fields in steps 2 to 6

| Field | What it does |
|---|---|
| **Active** | Turns the step on or off |
| **Entity** | The Dynamics table to use, by its plural Web API name, such as `phonecalls` or `contacts`. You must fill it in even if the step is off. |
| **Action** | **GET** finds a record, **POST** creates one and **PATCH** updates one. In step 2, use **GET** or **POST**. Step 4 is always **GET**. |
| **Request Body** | The columns to write, as JSON. For **POST** and **PATCH**. |
| **Query String** | The filter for **GET**, or the record ID for **PATCH** |
| **URI Preview** | The address that ConnectPath will call |
| **Queues** | The queues the step applies to. Leave it empty for all queues. |
| **Tab** | Step 4 only. Turn it on to open the record in a new browser tab. |

If one step uses the result of another, choose the same queues for both.

## Use contact values

You can use these values in the request body and the query string:

{% raw %}

| Value | What it is |
|---|---|
| `{{CustomerEndpoint}}` | The customer's phone number or email address |
| `{{InitiationTimestamp}}` | When the contact started |
| `{{Channel}}` | The channel |
| `{{Queue}}` | The queue |
| `{{Username}}` | The agent's username |
| `{{InitiationMethod}}` | How the contact started |
| `{{id}}` | The contact ID |
| `{{Attributes.name.value}}` | A contact attribute. Replace `name` with the attribute name. |
| `{{STEP2-Response.column}}` | A column from the record that step 2 found or created. Replace `column` with the column name. |

How you write a value depends on where it goes:

- **The whole value:** use the curly braces. `"phonenumber": "{{CustomerEndpoint}}"`
- **Part of a longer text:** leave the curly braces out. `"subject": "Call from CustomerEndpoint"`

{% endraw %}

If you use curly braces inside a longer text, they stay in the result.

Steps 3 and 5 also have a response: `STEP3-Response` and `STEP5-Response`. If **GET** finds more than one record, ConnectPath uses the first.

## Example: log each call

This example creates a phone call record for each contact, opens it for the agent, and updates it at the end. Change the table and columns to match your environment.

### Contact Initiated: create the record

- **Entity:** `phonecalls`
- **Action:** **POST**
- **Request Body:**

{% raw %}
```json
{
  "phonenumber": "{{CustomerEndpoint}}",
  "actualstart": "{{InitiationTimestamp}}",
  "subject": "Call from CustomerEndpoint"
}
```
{% endraw %}

To find an existing customer instead, use **Entity** `contacts`, **Action** **GET** and this query string. Keep the condition inside parentheses.

```
?$filter=(telephone1 eq 'CustomerEndpoint')&$top=1
```

The number in Dynamics must be in the same format as in Amazon Connect, such as `+15555550100`.

### Open URL for Agent: open the record

- **Entity:** `phonecalls`
- **Query String:**

{% raw %}
```json
{
  "appid": "{{appid}}",
  "pagetype": "entityrecord",
  "etn": "phonecall",
  "id": "{{STEP2-Response.activityid}}"
}
```
{% endraw %}

`etn` is the singular name of the table. {% raw %}`{{appid}}`{% endraw %} is the **AppId** from the first step.

### Contact Cleared: update the record

- **Entity:** `phonecalls`
- **Action:** **PATCH**
- **Query String:** `(STEP2-Response.activityid)`
- **Request Body:**

{% raw %}
```json
{
  "category": "{{Channel}}"
}
```
{% endraw %}

This step can run more than once for a contact, for example when someone changes the contact later. Use **PATCH**, so that you update one record instead of creating several.

### Recordings Ready: add the recording

- **Entity:** `phonecalls`
- **Action:** **PATCH**
- **Query String:** `(STEP2-Response.activityid)`
- **Request Body:** a column for each value you want to save

{% raw %}

| Value | What you get |
|---|---|
| `{{recordingUri}}` | The address of the recording file |
| `{{analysisUri}}` | The address of the analysis file |
| `{{transcriptContent}}` | The transcript text |

For example, with your own columns:

```json
{
  "new_recordingurl": "{{recordingUri}}",
  "new_transcript": "{{transcriptContent}}"
}
```

{% endraw %}

- Each value must be the whole value of its column. Don't add other text to it.
- The recording and the analysis arrive at different times, so ConnectPath sends two updates. Each update includes only the columns that belong to it.
- The transcript needs a column that can hold long text.
- The addresses point to files in your S3 bucket. People can open them only if they have access to that bucket.

## What agents see

The record opens in the **Dynamics** tab in **Engage**, or in a new browser tab if you turned on **Tab**. Until a contact is connected, the tab shows "Record will populate once connected to a call". The agent must be signed in to Dynamics and have access to the record.

## Test the integration

1. Make a test call and answer it.
2. Check that the record opens and has the right values.
3. End the call and check that the record is updated.
4. If you added recordings, wait for the recording to be ready and check the record again.
5. Repeat for each channel you use.

| Problem | What to check |
|---|---|
| No record is created | Step 2 is active and includes the queue. The client secret hasn't expired. The application user has a security role that can create the record. |
| The record is created but doesn't open | Step 4 is active and uses the same queues as step 2. **AppId** is correct. |
| Curly braces appear in the record | A value in a longer text has curly braces. Remove them. |
| The record isn't updated at the end | Step 5 uses the same queues as step 2, and its query string has the right ID column. |
| Recordings don't arrive | **Microsoft Dynamics recordings** is deployed. The bucket name is right in both places. Amazon EventBridge is on for the bucket. |
