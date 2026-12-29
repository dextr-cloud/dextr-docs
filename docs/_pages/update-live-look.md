---
title: "Set Up Live Look in Your Flows"
permalink: /update-live-look/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Live Look shows the contacts that are waiting in queue. To show the right queue and customer for each contact, set a few contact attributes in your Amazon Connect flows.

You do not need a Lambda function for this. If your flows still call the `addCallToQueue` function, you can replace it with these attributes.

## Attributes

Add a **Set contact attributes** block after the queue is set and before the contact is transferred to the queue. Each attribute is **User defined**. The names start with two lowercase letters L.

| Attribute | Value | Shows in Live Look |
| --- | --- | --- |
| `ll_queue_name` | System, **Queue name** | The queue |
| `ll_queue_arn` | System, **Queue ARN** | Links the contact to the queue |
| `ll_customer_endpoint` | System, **Customer endpoint**. For callbacks and chats, see below. | The customer's phone number or address |
| `ll_customer_id` | Any value that you choose, such as a customer name, an account number, or a line of business | The customer ID |

## Add the attributes to a flow

1. In Amazon Connect, open the flow that sends contacts to a queue.
2. After the **Set working queue** block, add a **Set contact attributes** block.
3. Add the four attributes from the table.
4. Connect both **Success** and **Error** to the next block, so that a problem with an attribute does not stop the contact.
5. Continue to **Transfer to queue**.
6. Save and publish the flow.

If several flows send contacts to queues, put the block in a flow module and use the module in each flow.

### Chats

The system customer endpoint is not useful for a chat. Set `ll_customer_endpoint` to a value that your chat widget sends, such as the customer's email address.

If one flow handles calls and chats, set the other three attributes first. Then use **Check contact attributes** on the system attribute **Channel**, and set `ll_customer_endpoint` in each branch.

![A flow sets the queue, sets three attributes, checks the channel, and then sets the customer endpoint differently for chat and voice](./update-live-look/media/image5.png)

### Callbacks

A customer can ask to be called back on a different number. In the flow that takes the number, set `ll_customer_endpoint` again after the customer enters it. Use the system attribute **Stored customer input**. You do not need to set the other attributes again.

## Test it

1. Call a number that uses the flow, and wait in the queue.
2. On the ConnectPath **Home** page, open **Live-look** and find the call. Check the queue, the customer endpoint, and the customer ID.

If the call does not appear, go to **Settings > Addons > Integrations / Extensions** and look at the **Amazon Connect Event Streams** card. **CTR**, **Agent**, and **Contact** should each show a recent event within one minute of a call. If they do not, check data streaming on your Amazon Connect instance. See [Onboarding](/onboarding/) or [Use an Existing Kinesis Stream](/kinesis/).
