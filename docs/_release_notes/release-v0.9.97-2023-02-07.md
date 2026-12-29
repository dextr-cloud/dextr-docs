---
title: "v0.9.97"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2023-02-07
layout: single
toc: true
toc_sticky: true
categories:
  - Release Notes
sidebar:
  nav: "docs"
---

## ConnectPath Release Notes, February 2023

### Add a feature in which a previously off-boarded instance can be onboarded again

A feature has been added in which a previously off-boarded instance can be onboarded again.
----
### Add a feature in which activity search result filters can be retroactively applied
A feature has been added in which activity search result filters can be retroactively applied, allowing the application of filters to previously retrieved search results.
----
### Add a feature in which agents can be reassigned to queues via drag and drop
A feature has been added in which agents can be reassigned to queues via drag and drop based on queue state and status observations made within ConnectPath. This feature is made available to users who have "all permissions" based ConnectPath Security Profiles.
----
### Add a feature in which an agent status duration, as displayed in the team status drawer reflects that of the longest call on hold, if multiple calls are placed on hold by the agent
A feature has been added in which an agent status duration, as displayed in the team status drawer reflects that of the longest call on hold, if multiple calls are placed on hold by the agent.
----
### Add a feature in which an E-Mail can be sent from ConnectPath without an active Conversation (origination)
A feature has been added in which an E-Mail can be sent (originated) from ConnectPath without an active Conversation, similar to an SMS or MMS based conversation. The agent needs to be available as the feature Creates a Task against a contact flow that routes the task to the agent. As a result, a brief modal will be displayed that is auto accepted. To setup you need to enable E-Mail Webhooks in the instance first (and if E-Mail Webhooks are already setup, you will need to add a default E-Mail Address), then Enable Outbound Messages, selecting a purpose built Contact Flow to use. The contact flow should be a simple flow that routes the contact to the current agent. The E-Mail Address to initiate conversation with can be Free form or Directory, currently no support for Quick Connects due to their alignment to voice only contacts. After conversation is ended by the agent, further messages from customer follow standard inbound flow. In-line translation and pre-canned scripts are both supported.
----
### Add a feature in which an error is displayed if an Iframe integration receives a blank attribute value
A feature has been added in which an error is displayed if an Iframe integration receives a timeout, null or blank attribute value.
----
### Add a feature in which confirmation is requested when a customer attempts to offboard an instance
A feature has been added in which confirmation is requested when a customer attempts to offboard an instance.
----
### Add a feature in which customers or partners may associate an instance with a partner
A feature has been added in which customers or partners may associate an instance with a partner from a drop down list, either during the onboarding process or retroactively, after the onboarding process.
----
### Add a feature in which ConnectPath users are presented with a visual indicator of their network health as it relates to connectivity to ConnectPath services
A feature has been added in which ConnectPath users are presented with a visual indicator of their network health as it relates to connectivity to ConnectPath services. The ConnectPath client will check connectivity to the ConnectPath regional endpoint every 10 seconds, and based on latency will display a Green or Red indicator.
----
### Add a feature in which Microsoft Edge is officially supported by ConnectPath
A feature has been added in which Microsoft Edge is officially supported by ConnectPath.
----
### Add a feature in which the Enghouse Interactive SmartDial solution is embedded within ConnectPath
A feature has been added in which the Enghouse Interactive SmartDial solution is embedded within ConnectPath. ConnectPath administrators may add the unique identifier of their Enghouse Interactive SmartDial solution under the Integration Tab of their ConnectPath Instance Settings and users, under the Engage tab will see a new sub tab containing call controls and records supplied by the Enghouse Interactive SmartDial solution.
----
### Add a feature in which the entire chat history of a contact can be displayed to the agent, including past sessions that may have involved other agents
A feature has been added in which the entire chat history of a contact, based on attribute, will be displayed to the agent, which includes past sessions that may have involved other agents.
----
### Add a feature in which the native CCP can be opened in a new window to minimize screen real estate
A feature has been added in which, on a per user basis, a user may set, in their preferences, whether or not the CCP (SoftPhone) should open in a new window. Upon setting this preference and refreshing the ConnectPath tab, the user's Engage tab will no longer show the SoftPhone and will instead show the Amazon Connect native SoftPhone (CCP) in a new window. This feature is primarily intended for users who utilize ConnectPath to make/receive voice contacts and perform the majority of their tasks in another, non-integrated application, such as a CRM.
----
### Add a feature in which users may provide a physical address for purposes of providing location information in the event of a 911 call being initiated from ConnectPath
A feature has been added in which users may provide a physical address for purposes of providing location information in the event of a 911 call being initiated from ConnectPath. Note that this feature is only enabled for instances configured for the United State Country Code (1) and requires changes to your Contact Flows and Validation prior to utilizing. Additional information can be found on our Docs site.
----
### Add feature in which permissioned users may generate API requests to manage directories in ConnectPath
A feature has been added in which permissioned users may generate API requests to manage directories in ConnectPath. This allows individual or bulk management of directory entries via scripts or other code for use cases such as importing from a CSV or exporting to a CSV. Permissions are restricted to Instance Admins and Swagger documentation can be found on our Docs site.
----
### Add feature in which permissioned users may generate API requests to manage users in ConnectPath
A feature has been added in which permissioned users may generate API requests to manage users in ConnectPath. This allows individual or bulk management of user entries via scripts or other code for use cases such as importing from a CSV or exporting to a CSV. Permissions are restricted to Instance Admins and Swagger documentation can be found on our Docs site.
----
### Add feature in which sent/received messages in the E-Mail channel can be auto-translated
A feature has been added in which an agent can toggle on/off the automatic translation of E-Mail messages received from a customer and sent to a customer. This feature must be enabled at the start of E-Mail, or the page must be refreshed if it is enabled later, for it to take effect. Note that this feature leverages Amazon Translate and may incur additional (minor) costs.
----
### Correct a behavior in the directory in which the cell phone field is mislabeled

A defect has been corrected in which in the directory where the cell phone field is mislabeled.
----
### Correct a behavior in which a header is not displayed correctly when localized
A defect has been corrected in which a header is not displayed correctly when localized.
----
### Correct a behavior in which a reference to security profiles is mislabeled
A defect has been corrected in which a reference to ConnectPath security profiles is mislabeled.
----
### Correct a behavior in which agent status duration does not reset upon becoming available
A defect has been corrected in which the agent status duration does not reset upon becoming available.
----
### Correct a behavior in which agent to agent calling and/or agent monitor/barge functions occasionally fail
A defect has been corrected in which agent to agent calling and/or agent monitor/barge functions occasionally fail.
----
### Correct a behavior in which an agent cannot end chat conversation
A defect has been corrected in which an agent cannot end chat conversation.
----
### Correct a behavior in which columns are not localized
A defect has been corrected in which columns are not localized.
----
### Correct a behavior in which double clicking on a directory or quick connect record does not result in the expected outcome
A defect has been corrected in which double clicking on a directory or quick connect record does not result in the expected outcome.
----
### Correct a behavior in which histogram counts do not match activity search counts
A defect has been corrected in which histogram counts do not match activity search counts.
----
### Correct a behavior in which incorrect validation is performed against a phone number entered in a directory
A defect has been corrected in which incorrect validation is performed against a phone number entered in a directory.
----
### Correct a behavior in which logged out users continue to be displayed in team status drawer
A defect has been corrected in which logged out users continue to be displayed in team status drawer.
----
### Correct a behavior in which missed calls are not reflected in counts
A defect has been corrected in which missed calls are not reflected in counts.
----
### Correct a behavior in which queue data may not be displayed in ConnectPath
A defect has been corrected in which queue data may not be displayed in ConnectPath.
----
### Correct a behavior in which the redial button is not correctly localized
A defect has been corrected in which the redial button is not correctly localized.
----
### Correct a behavior in which the redial button might not be enabled
A defect has been corrected in which the redial button might not be enabled for use.
----
### Correct a behavior where agent status changes without Connect, agent or supervisor intervention
A defect has been corrected in which agent status changes without Connect, agent or supervisor intervention.
----
### Correct a behavior where agent to agent calls are not updated in recent activity
A defect has been corrected in which agent to agent calls are not updated in recent activity.
----
### Correct a behavior where ending a chat contact results in a 1 task notification
A defect has been corrected in which ending a chat contact results in a 1 task notification.
----
### Correct a behavior where reports do not match
A defect has been corrected in which reports cannot be tied out.
----
### Correct a behavior where updating the S3 bucket for reports does not save
A defect has been corrected in which updating the S3 bucket for reports does not save.
----