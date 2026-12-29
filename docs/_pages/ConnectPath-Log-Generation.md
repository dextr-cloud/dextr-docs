---
title: "ConnectPath Log Generation"
permalink: /ConnectPath-Log-Generation/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

ConnectPath support may ask you for logs. There are two kinds:

| Log | Use it for |
| --- | --- |
| **CCP logs** | Missed calls, status changes, call quality, and errors from Amazon Connect |
| **Developer Tools logs** | Slow or failing pages, and errors in the browser |

## CCP logs

**Download the logs as soon as the problem happens.** They are lost when you reload the page or sign out, and older entries are removed over time.

1. Finish the contact. Set your status to one that does not receive contacts.
2. Open the user menu in the sidebar and choose **Help & support**.
3. Choose **Go to Diagnostics**.
4. Choose **Download CCP Logs**. The file goes to your browser's download folder.
5. Rename the file with the date, the agent's name and the problem.
6. Attach the file to your [support ticket](/support/#support-tickets).
7. Set your status back to **Available**.

The logs can contain customer phone numbers. Share them only with people who need them.

### Save CCP logs automatically

An administrator can send every agent's CCP logs to Amazon CloudWatch in your own AWS account. Then agents do not have to download them. See [CCP logs in your AWS account](/ccp-logs/).

## Developer Tools logs

**Warning: a HAR file contains your session tokens and customer data.** Anyone who has the file may be able to use your session until it expires. Attach it only to a support ticket. Do not send it by email or chat. Sign out of ConnectPath when you are finished, and delete your copies when the ticket is closed.
{: .notice--danger}

These steps are for Google Chrome.

### Start recording

1. Set your status to one that does not receive contacts.
2. Sign out of ConnectPath. Close all ConnectPath and Amazon Connect tabs.
3. Open a new tab and go to `https://go.connectpath.cx`. Do not sign in yet.
4. Press **F12**. If nothing happens, open the Chrome menu (three dots) and choose **More tools > Developer tools**.
5. To move the tools to their own window, open the three-dot menu in the Developer Tools pane. Next to **Dock side**, choose the first icon.

   ![Developer Tools menu, with the icon for a separate window marked next to Dock side](/assets/images/Log-Generation/log-generation-7.png)

6. In the **Network** tab, select **Preserve log**.
7. Sign in to ConnectPath and repeat the steps that cause the problem.

Developer Tools records only the tab where you opened it. Keep it open until you have saved both files.

### Save the files

1. Set your status to one that does not receive contacts.
2. In the **Network** tab, choose the download (down arrow) icon to export a HAR file.
3. In the **Console** tab, right-click any entry and choose the option to save the log.
4. Put the date and the agent's name in both file names.
5. Put both files in one zip file.
6. Attach the zip file to your [support ticket](/support/#support-tickets).

If your account does not have support tickets, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) first and ask how to send the file. Do not attach it to the email.
