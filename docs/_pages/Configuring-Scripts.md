---
title: "Scripts"
permalink: /Configuring-Scripts/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Scripts are prepared text that agents can add to a message or a note. Go to **Settings** > **Setup** > **Scripts**.

## Before you start

You need the **Scripts** permission: View, Create, Edit or Remove. See [Permission Groups](/Permission-Groups/).

## Add a script

1. Choose **New**.
2. Enter a **Name** of 3 to 40 characters.
3. Enter the **Text**.
4. Choose at least one queue in **Queues**.
5. Choose at least one **Channel**: SMS, email, chat, voice or task.
6. Choose the **Type**.
7. Choose **Save**.

| Type | Who can use it | Where it appears |
| --- | --- | --- |
| **Global** | Everyone | SMS, email and chat |
| **Private** | Only you | SMS, email and chat |
| **Note Global** | Everyone | Notes |
| **Note Private** | Only you | Notes |

Agents see a script only when one of its queues is in their routing profile.

You can use HTML only when email is the only channel you chose.

## Add contact details to a script

Put an attribute name in double braces to fill in a value from the contact. For example:

{% raw %}
```
Hello {{customer_name}}, thank you for contacting us.
```
{% endraw %}

When an agent chooses the script, ConnectPath fills in the value from the contact's attributes. If the contact does not have that attribute, ConnectPath asks the agent to enter a value.

Use each attribute only once in a script. If you repeat one, you see "Attributes with same name are not allowed."

## Check the text with Spell Check

**Spell Check** uses AI to correct your text. It also rewrites the text in a neutral, formal business style, and it replaces what is in the **Text** field.

Read the result before you save. Check that attribute names in braces have not changed and that the end of a long script has not been cut off. If you don't want the new text, close the window without saving.

## Use a script

- **In a message:** open the scripts list in the SMS, chat or email conversation and choose a script. The text goes into the message box. Edit it if needed, then send it.
- **In a note:** open **Insert Template** and choose a **Note Global** or **Note Private** script.

## Change or remove a script

Edit a script from the list, then choose **Update**. Delete a script from the same list.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| An agent does not see a script | The script's queue is in the agent's routing profile, the script includes that channel, and its type is not **Private**. |
| A script is missing in Notes | Its type is **Note Global** or **Note Private**. |
| "Scripts with HTML are only supported for e-mails." | Remove the HTML, or make email the only channel. |
