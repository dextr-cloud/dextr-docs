---
title: "Salesforce Integration"
permalink: /salesforce/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

The **Salesforce Integration** card sends an event to Salesforce when a call recording has been analyzed. The event can carry the recording address, the analysis address, the transcript and the contact ID.

## Before you start

You need:

- The **Integration** permission in ConnectPath with **View** and **Edit**.
- Call recording and Contact Lens post-call analytics turned on in your contact flows. ConnectPath sends the event when the analysis file is ready.
- In Salesforce:
  - a connected app that allows the OAuth **client credentials** flow, with its client ID and client secret
  - a platform event with a field for each value you want to receive

## Set up the recordings event

1. Go to **Settings > Addons > Integrations / Extensions**.
2. On the **Salesforce Integration** card, choose **Configure**.
3. The first two steps are **Contact Initiated** and **Contact Cleared**. ConnectPath does not run them from its web app. Leave **Active** off and choose **Next** in each, unless ConnectPath support tells you to use them.
4. In the **Recordings Ready** step, turn on **Active**.
5. Fill in the fields:

| Field | What to enter |
| --- | --- |
| **Name** | A name for this connection. |
| **Flow Name** | The name of the Salesforce flow. |
| **Authentication URI** | The full address of your Salesforce OAuth token endpoint. |
| **Autolaunch URI** | The address of the Salesforce flow. |
| **Platform Event URI** | The full address that creates your platform event. ConnectPath sends the event here. |
| **Client ID** and **Client Secret** | From your Salesforce connected app. After you save, the secret shows as **Saved**. Leave it blank to keep it. |
| **Request Body** | The event, as valid JSON. See below. |

6. Choose **Submit**.

## Request body

Use the API names of your platform event fields as the keys. Each value must be exactly one of these placeholders:

{% raw %}
| Placeholder | Value |
| --- | --- |
| `{{contactId}}` | The Amazon Connect contact ID |
| `{{recordingUri}}` | The S3 address of the recording |
| `{{analysisUri}}` | The S3 address of the Contact Lens analysis file |
| `{{transcriptContent}}` | The transcript |

For example:

```json
{
  "Contact_Id__c": "{{contactId}}",
  "Recording__c": "{{recordingUri}}",
  "Analysis__c": "{{analysisUri}}",
  "Transcript__c": "{{transcriptContent}}"
}
```
{% endraw %}

- Do not add other text to a value. Anything that is not exactly one placeholder is sent as an empty value.
- Do not nest objects. Only the top level is filled in.
- The addresses point to your own S3 bucket. People who open them need access to that bucket.
- Transcripts can contain personal data. Check who can read the event in Salesforce before you send them.

## Test it

1. Make a short recorded call.
2. Wait for Contact Lens to finish the analysis.
3. Check in Salesforce that the event arrived.

If it did not, check that the analysis file exists in your S3 bucket, then check the addresses and the connected app. If the settings are correct, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com).
