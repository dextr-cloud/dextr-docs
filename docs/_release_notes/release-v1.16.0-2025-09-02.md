---
title: "v1.16.0"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2025-09-02
layout: single
toc: true
toc_sticky: true
categories:
- Release Notes
sidebar:
nav: "docs"
---

## ConnectPath Release Notes, September 2025

## Breaking Changes

----

While not a breaking change, it’s important to note that this release focused on significant modernization of our front end, and while we do not encounter functional differences, there may be some slight visual differences, primarily intended to drive consistency in the areas of the UI that previously lacked that. Further, we have updated the backend runtimes (including the customer deployable), to address AWS end of support notifications.

----

## Major Features

----

### Add a feature in which additional capabilities are available with the Gryphon API
CS0032831, CS0032775
A feature has been added where additional capabilities are available with the Gryphon API (all outbound initiation methods for voice are supported, the agent is placed into an unavailable state while the Gryphon API is checked, the reason for denial is displayed and displayed as a modal rather than a toaster and the agent must click it to make it go away.

----

### Add a feature in which pre-dialing rules may be specified that utilize a third party API to allow, deny or translate a phone number being dialed
A feature has been added where pre-dialing rules may be specified that utilize a third party API to allow, deny or translate a phone number being dialed, which effectively let’s customers opt into or out of Gryphon without our support.

----

### Add a feature in which CRM integration supports the selection of all or specific queues, channels, and directions
CS0032855
A feature has been added where CRM integration supports the selection of all or specific queues, channels, and directions.

----

### Add a feature in which Dynamics configuration may be tied to specific queues as to control the invocation based on the direction of the contact
A feature has been added where Dynamics configuration may be tied to specific queues as to control the invocation based on the direction of the contact (e.g. inbound queue versus outbound queue).

----

### Add a feature in which task templates have congruency with Amazon Connect
A feature has been added where task templates have congruency with Amazon Connect.

----

### Add a feature in which the Livelook widget may be opened in a modal to display additional details, sort options and filters
CS002822

A feature has been added where the Livelook widget may be opened in a modal to display additional details, sort options and filters.

----

## Supporting Features

----

### Add a feature in which activity permission will apply to related activity
A feature has been added where activity permission will apply to related activity.

----

### Add a feature in which administrators (e.g., instance-wide setting) may choose how notes are saved/retrieved across contacts and customer (or custom customer) endpoints
CS0029675
CS0033093
A feature has been added where administrators (e.g., instance-wide setting) may choose how notes are saved/retrieved across contacts and customer (or custom customer) endpoints.

----

### Add a feature in which administrators may opt to fall back to custom Web RTC behavior that allows whisper coaching, legacy MOS scores, etc.
CS0031462, CS0031248, CS0033329
A feature has been added where administrators may opt to fall back to custom Web RTC behavior that allows whisper coaching, legacy MOS scores, etc.

----

### Add a feature in which an agent may self-select whether the ConnectPath instance of Amazon Connect should be used to carry the audio path
CS0032884
A feature has been added where an agent may self-select whether the ConnectPath instance of Amazon Connect should be used to carry the audio path (e.g., VDI scenarios).

----

### Add a feature in which an audio input device is not required to use ConnectPath by providing support for VB-Audio
CS0033535
A feature has been added where an audio input device is not required to use ConnectPath by providing support for VB-Audio.

----

### Add a feature in which chat cards on the engage screen may be sorted by oldest or longest idle
CS0032903
A feature has been added where chat cards on the engage screen may be sorted by oldest or longest idle.

----

### Add a feature in which customer and agent chat messages are more clearly delineated
CS0032891
A feature has been added where customer and agent chat messages are more clearly delineated.

----

### Add a feature in which dispositions in activity detail are filtered on the related queue
CS0029379
A feature has been added where dispositions in activity detail are filtered on the related queue.

----

### Add a feature in which Guided Flow suggestions from Q may be clicked
A feature has been added where Guided Flow suggestions from Q may be clicked.

----

### Add a feature in which Outbound Tasks (E-Mail/SMS), will use the routing profile of the agent to determine which dispositions should be displayed
A feature has been added where Outbound Tasks (E-Mail/SMS), will use the routing profile of the agent to determine which dispositions should be displayed (e.g. lookup queues by routing profile).

----

### Add a feature in which references to dextr.cloud E-Mails have been updated to connectpath.cx
A feature has been added where references to dextr.cloud E-Mails have been updated to connectpath.cx.

----

### Add a feature in which the CC field is visible to agents using E-Mail
CS0030598
A feature has been added where CC field is visible to agents using E-Mail.

----

### Add a feature in which the CloudFormation templates used by ConnectPath utilized a newer version of NodeJS and have additional granular permissions added
A feature has been added where the CloudFormation templates used by ConnectPath utilized a newer version of NodeJS and have additional granular permissions added.

----

### Add a feature in which the ConnectPath UI is available via simplified Chinese
A feature has been added where the ConnectPath UI is available via simplified Chinese.

----

### Add a feature in which URLs are clickable when task templates utilize this field-type
CS0033014, CS0033012, CS0033130
A feature has been added where URLs are clickable when task templates utilize this field-type.

----

### Add a feature in which usability of quick responses is improved through use of the title and pagination
CS0032978
A feature has been added where usability of quick responses is improved through use of the title and pagination.

----

### Add a feature to handle getstate() deprecation in the Amazon Connect SDK
A feature has been added where getstate() deprecation in the Amazon Connect SDK is handled.

----

### Add a feature where multiple domains may be utilized when sending an E-Mail
A feature has been added where multiple domains may be utilized when sending an E-Mail

----

### Add a feature where old historical reporting may be hidden via a default permission
CS0033538
A feature has been added where old historical reporting may be hidden via a default permission.

----

### Add a feature where the contacts (quick connects) model may filter on destinations by channel
CS0030966
A feature has been added where contacts (quick connects) model may filter on destinations by channel.

----

### Add a feature where, when a contact is received, a specific tab may be consistently opened as a default as a personal setting
CS0023674, CS0030549
A feature has been added where when a contact is received, a specific tab may be consistently opened as a default as a personal setting.

----

### Add a feature where, when a contact is received, a specific tab may be consistently opened as a default as an instance-wide setting that overrides a personal setting, if set
CS0030549
A feature has been added where when a contact is received, a specific tab may be consistently opened as a default as an instance-wide setting that overrides a personal setting, if set.

## Defects

----

### Correct a behavior in which ACGR cards fail to be deployed successfully
A defect has been corrected where ACGR cards fail to be deployed successfully.

----

### Correct a behavior in which activity records are duplicated
CS0032844
A defect has been corrected where activity records are duplicated.

----

### Correct a behavior in which agent to agent chat does not work
CS0029882
CS0029475
A defect has been corrected where agent to agent chat does not work.

----

### Correct a behavior in which mismatched timezone result in unexpected behavior in the activity search date/time picker
A defect has been corrected where mismatched timezone result in unexpected behavior in the activity search date/time picker.

----

### Correct a behavior in which the CRM Integration page is not loaded when an attribute is expected but not populated
CS0033133
A defect has been corrected where the CRM Integration page is not loaded when an attribute is expected but not populated.

----

### Correct a behavior in which the default country does not persist between logins
CS0029517
A defect has been corrected where the default country does not persist between logins.

----

### Correct a behavior in which the Dynamics CRM Integration invokes the specified API endpoint for missed and rejected calls
CS0033589
A defect has been corrected where the Dynamics CRM Integration invokes the specified API endpoint for missed and rejected calls.

----

### Correct a behavior in which the e911 address is stored incorrectly
A defect has been corrected where the e911 address is stored incorrectly.

----

### Correct a behavior in which the user list in the team status drawer is limited to 100 users
CS0031786
A defect has been corrected where the user list in the team status drawer is limited to 100 users.

----

### Correct a behavior in which there is a long delay when initiating agent to agent calling
CS0031501
A defect has been corrected where there is a long delay when initiating agent to agent calling.

----

### Correct a behavior in which contacts time series charts display inflated values
CS0029490
A defect has been corrected where contacts time series charts display inflated values.

----

### Correct a behavior in which telemetry data is not saved to the contact
A defect has been corrected where telemetry data is not saved to the contact.

----

### Correct a behavior in which V2 Metrics do no populate the home screen dashboard when enabled
CS0033705
A defect has been corrected where V2 Metrics do no populate the home screen dashboard when enabled.

----

### Correct a behavior in which, when typing a phone number on the engage screen, the field loses focus
CS0033022
A defect has been corrected where when typing a phone number on the engage screen, the field loses focus.

----