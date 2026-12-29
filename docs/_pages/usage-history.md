---
title: "Usage history"
permalink: /usage-history/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Usage history shows how many hours your agents were logged in to ConnectPath each month, and how many of those hours were billed. It covers up to 36 months.

**You need** access to the [ConnectPath Admin portal](/admin-portal/).

## Open usage history

1. Sign in to the [Admin portal](https://go.connectpath.cx/admin/).
2. Select the instance.
3. Open the **Usage history** tab.

The figures are for one instance. If you have several, open each one.

## What the page shows

| Tile | Meaning |
| --- | --- |
| **Total agent hours** | All logged-in agent time in the period |
| **This month** | Hours so far this month, and the number of active agents |
| **Peak month** | The month with the most hours |
| **Months with usage** | Months that have any usage, and the average hours for those months |

**Agent hours by month** is a chart of the same period. Point to a bar to see its value.

**Monthly usage log** lists each month, newest first:

| Column | Meaning |
| --- | --- |
| **Month** | Calendar month, in UTC |
| **Agent hours** | Total time that agents were logged in. ConnectPath counts it in minutes and shows hours to one decimal. |
| **Active agents** | Number of different agents who logged in |
| **Active days** | Number of days with any usage |
| **Billed hours** | Hours already billed. A dash means that no billing summary exists for the month. |
| **Unbilled hours** | Hours recorded but not billed yet |
| **Dimension** | The billing unit recorded with the usage |

Months without usage are hidden. To see them, select **Show months with no usage**.

**Agent hours** and **Billed hours** are counted separately, so they may not match exactly.

## Download the data

Choose **Download CSV**. The file is named `usage-<alias>.csv`. It holds every month in the period, including months with no usage, and adds two columns: **Settled minutes** and **Unsettled minutes**.

## See usage by agent

For the current month only, open the **Overview** tab and find the **Usage** card. **Per-agent usage this month** lists each agent and date.

## If there is no data

| Message | Meaning |
| --- | --- |
| Usage history failed to load. | Choose **Retry**. |
| No metered usage recorded for this instance in the past 36 months. | No agent has used this instance in the period. |
| Marketplace metering is not available on this deployment. | This instance is not metered through AWS Marketplace. |

If a figure looks wrong, download the CSV and send it to [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) with the month in question.
