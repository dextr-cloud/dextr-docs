---
title: "Post Call Surveys"
permalink: /Post-Contact-Surveys/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

A post call survey asks the customer questions after the agent leaves the call. The customer answers on the phone keypad. ConnectPath can create the Amazon Connect contact flow for you.

Go to **Settings** > **Configuration** > **Post Call Surveys**.

## Before you start

You need:

- The **Post Call Surveys** permission: View, Create, Edit or Remove. See [Permission Groups](/Permission-Groups/).
- Access to edit and publish contact flows in Amazon Connect.

## Create a survey

### Name the survey

1. Choose **New Survey**.
2. On the **Survey Name** tab, enter the name, description and identifier. Each needs at least 2 characters.

You cannot change the name later. The name and the identifier must be different from those of your other surveys.

The identifier must start with a letter, an underscore or a dollar sign. After that, use only letters, numbers, underscores and dollar signs. Don't use spaces.

### Add questions

1. Open the **Questions & Answers** tab.
2. Enter the question. ConnectPath reads it aloud to the customer.
3. Enter the **Contact Attribute**. The answer is saved under this name. Follow the same naming rules as the identifier, and use a different name for each question.
4. Enter each answer: the text to read, and its numeric value. Choose **Add another answer** for more.
5. Choose **Add to survey**.

A survey can have up to four questions.

**Use values from 0 to 9.** The form accepts values up to 100, but the contact flow that ConnectPath creates reads only one key press for each question.

### Create the contact flow

1. Go back to the **Survey Name** tab.
2. Next to "Create or update a Contact Flow that applies this configuration in Amazon Connect?", tick **Yes**.
3. Choose **Save**.

If the flow already exists, this replaces it, including changes that someone made in Amazon Connect.

## Connect the survey to your calls

1. In Amazon Connect, open the contact flow that handles your inbound calls.
2. Add a **Set disconnect flow** block near the start.
3. Choose the survey's contact flow.
4. Save and publish the flow.
5. Make a test call. Let the agent end the call, and stay on the line.

The customer must stay on the line after the agent disconnects. For each question, the customer has 5 seconds to press a key.

### Use your own contact flow

If you build the survey flow yourself, set a contact attribute with the key `DextrSurvey` and the survey's identifier as the value. Save each answer in the contact attribute you chose for that question.

## See the results

- **Home:** select a queue, then choose **Post Call Surveys** in the contacts list and choose the survey. You see the scores, **Total Responses** and **Total Agents**. See [Home](/home/).
- **Activity:** open a contact to see the answers in its attributes. See [Activity](/activity/).

## Troubleshooting

| Problem | What to check |
| --- | --- |
| The customer does not hear the survey | The inbound flow has the **Set disconnect flow** block and is published, and the customer stayed on the line after the agent ended the call. |
| A two-digit answer is not saved correctly | Change the values to a single digit and save the survey again with **Yes** ticked. |
| "Please select a queue to see survey results" | Select one queue on Home first. |
