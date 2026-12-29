---
title: "v1.3.0"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2023-06-27
layout: single
toc: true
toc_sticky: true
categories:
- Release Notes
sidebar:
nav: "docs"
---

## ConnectPath Release Notes, June 2023

### Add a feature in which a new Activity Search page is present, that allows in-line filtering and sorting, up to 5,000 results and downloadable results with less clicks 

A feature has been added in which a new Activity Search page is present, that allows in-line filtering and sorting, up to 5,000 results and downloadable results with less clicks. The "old" Activity Search page will be deprecated in a future release of ConnectPath (with prior notification).

----

### Add a feature in which a newer Jabra SDK is utilize to help eliminate inconsistent behavior across Jabra Headset models 
A feature has been added in which a newer Jabra SDK is utilize to help eliminate inconsistent behavior across Jabra Headset models. In a future release we will add the ability to toggle between old and new versions of the SDK to ensure as broad support as possible for Jabra Headset models.

----

### Add a feature in which a user may favorite a default screen under their preferences in ConnectPath. Upon login this screen will be the first screen displayed. Currently and without making a selection, this screen is the home screen 
A feature has been added in which a user may favorite a default screen under their preferences in ConnectPath. Upon login this screen will be the first screen displayed. Currently and without making a selection, this screen is the home screen.

----

### Add a feature in which additional metrics are displayed under queue management, derived from the same metrics on the home screen and carrying the same refresh rate (1 minute or less) 
A feature has been added in which additional metrics are displayed under queue management, derived from the same metrics on the home screen and carrying the same refresh rate (1 minute or less).

----

### Add a feature in which changes made by queue management are easily searched via filters against the audit entries 
A feature has been added in which changes made by queue management are easily searched via filters against the audit entries.

----

### Add a feature in which commas may be used in either the Engage screen or Directory contacts to indicate that any digits to the right of the commas should be entered as DTMF after a contact has been connected. This is generally used to reach individuals behind extensions that do not have a DID number available 
A feature has been added in which commas may be used in either the Engage screen or Directory contacts to indicate that any digits to the right of the commas should be entered as DTMF after a contact has been connected. This is generally used to reach individuals behind extensions that do not have a DID number available.

----

### Add a feature in which customers may access ConnectPath using the connectpath.cx domain; first time customers will have their Amazon Connect instance automatically allow-listed for this new domain and users may opt to use either the old domain or the new domain, please see https://docs.connectpath.cx/system-requirements/ for a listing of the FQDNs under this new domain
A feature has been added in which customers may access ConnectPath using the connectpath.cx domain; first time customers will have their Amazon Connect instance automatically allow-listed for this new domain and users may opt to use either the old domain or the new domain, please see https://docs.connectpath.cx/system-requirements/ for a listing of the FQDNs under this new domain.

----

### Add a feature in which during a cold transfer the user is informed that the transfer is in progress and the user will be disconnected from the call once the transfer completes. This will only be displayed during cold/blind transfers for customers whose Amazon Connect instances have Multiparty calling enabled and is intended to be a workaround due to a defect confirmed by AWS in which the two parties may not hear each other after the transfer has been completed. After AWS has corrected this defect this feature may be rolled back, with prior notice
A feature has been added in which during a cold transfer the user is informed that the transfer is in progress and the user will be disconnected from the call once the transfer completes. This will only be displayed during cold/blind transfers for customers whose Amazon Connect instances have Multiparty calling enabled and is intended to be a workaround due to a defect confirmed by AWS in which the two parties may not hear each other after the transfer has been completed. After AWS has corrected this defect this feature may be rolled back, with prior notice. 

----

### Add a feature in which external calls transferred from contact flows are represented in the Activity Search screen
A feature has been added in which external calls transferred from contact flows are represented in the Activity Search screen.

----

### Add a feature in which non-English Translations have been added to queue management
A feature has been added in which non-English Translations have been added to queue management.

----

### Add a feature in which notifications and notification counters for Chat has been improved
A feature has been added in which notifications and notification counters for Chat has been improved.

----

### Add a feature in which post contact surveys have been enhanced
A feature has been added in which post contact surveys have been enhanced.

----

### Add a feature in which queue rebalancing does not display deleted users
A feature has been added in which queue rebalancing does not display deleted users.

----

### Add a feature in which SMTP errors are presented to the front end in the case that an E-Mail cannot be sent to facilitate troubleshooting of customer supplied SMTP server
A feature has been added in which SMTP errors are presented to the front end in the case that an E-Mail cannot be sent to facilitate troubleshooting of customer supplied SMTP server

----

### Add a feature in which the activity search (new activity search only) results will display an indicator if an script was used for a given activity. The script must not be edited after being selected for this to report correctly 
A feature has been added in which the activity search (new activity search only) results will display an indicator if an script was used for a given activity. The script must not be edited after being selected for this to report correctly.

----

### Add a feature in which the Agent Queue name will be resolved to the Agent Username in Activity Search and Activity Detail screens 
A feature has been added in which the Agent Queue name will be resolved to the Agent Username in Activity Search and Activity Detail screens.

----

### Add a feature in which the Amazon Connect instance quota will be checked before a new routing profile has been created under queue rebalancing, when less than 10 available routing profiles remain, a warning will be displayed, when 0 remain, the action will throw an error. Queue management attempts to use unused routing profiles (previously created by queue management) before creating a new routing profile 
A feature has been added in which the Amazon Connect instance quota will be checked before a new routing profile has been created under queue rebalancing, when less than 10 available routing profiles remain, a warning will be displayed, when 0 remain, the action will throw an error. Queue management attempts to use unused routing profiles (previously created by queue management) before creating a new routing profile.

----

### Add a feature in which the onboarding of a new Amazon Connect instance is easier due to reduced fields that require input during the onboarding process 
A feature has been added in which the onboarding of a new Amazon Connect instance is easier due to reduced fields that require input during the onboarding process.

----

### Add a feature in which the queue management interface has been enhanced
A feature has been added in which the queue management interface has been enhanced.

----

### Add a feature in which the user info panel can be rendered in lower resolution settings
A feature has been added in which the user info panel can be rendered in lower resolution settings.

----

### Add a feature in which user status and routing profile are refreshed in real time in queue management 
A feature has been added in which user status and routing profile are refreshed in real time in queue management.

----

### Add a feature in which usernames in queue management are not wrapped but are instead truncated with the full version of the username available as a tooltip 
A feature has been added in which usernames in queue management are not wrapped but are instead truncated with the full version of the username available as a tooltip.

----

### Add features in which users are warned before a script is deleted and private scripts are usable only by the user that created them 
A feature has been added in which users are warned before a script is deleted and private scripts are usable only by the user that created them.

----

### Add support for Office 365 OAUTH authentication for SMTP in standard Office 365 Regions for E-Mail Integration 
A feature has been added for Office 365 OAUTH authentication for SMTP in standard Office 365 Regions for E-Mail Integration. You may read more about it under <https://docs.connectpath.cx/emailTask/>.

----

### Correct a behavior in which a call in progress (in the case of a transfer) cannot be cancelled so that another number may be attempted 
A defect has been corrected in which a call in progress (in the case of a transfer) cannot be cancelled so that another number may be attempted.

----

### Correct a behavior in which a post contact survey was not renamable. This was corrected by utilizing an internal reference and existing post contact surveys may need to be manually updated by CloudHesive 
A defect has been corrected in which a post contact survey was not renamable. This was corrected by utilizing an internal reference and existing post contact surveys may need to be manually updated by CloudHesive.

----

### Correct a behavior in which a second question with different values will overwrite the first questions values in a post contact survey 
A defect has been corrected in which a second question with different values will overwrite the first questions values in a post contact survey.

----

### Correct a behavior in which a user cannot set an E911 address if the instance uses SAML based authentication 
A defect has been corrected in which a user could not set an E911 address if the instance uses SAML based authentication.

----

### Correct a behavior in which a user initiated contact will spawn a new conversation when the user initiated conversation is ended 
A defect has been corrected in which a user initiated contact spawned a new conversation when the user initiated conversation is ended.

----

### Correct a behavior in which a user may not be able to see his/her own post contact survey results 
A defect has been corrected in which a user may not be able to see his/her own post contact survey results.

----

### Correct a behavior in which an instance with more than one post contact survey would not account for the data from additional post contact surveys
A defect has been corrected in which an instance with more than one post contact survey would not account for the data from additional post contact surveys.

----

### Correct a behavior in which an user cannot cold transfer to a quick connect if Multiparty calling is enabled 
A defect has been corrected in which a user could not cold transfer to a quick connect if Multiparty calling is enabled.

----

### Correct a behavior in which an users username is populated in the redial button
A defect has been corrected in which an users username is populated in the redial button.

----

### Correct a behavior in which averages in post contact survey widget are not consistently calculated based on all users versus username filter 
A defect has been corrected in which averages in post contact survey widget are not consistently calculated based on all users versus username filter.

----

### Correct a behavior in which certain customers could not use the alias of their alias to log into ConnectPath 
A defect has been corrected in which certain customers could not use the alias of their alias to log into ConnectPath.

----

### Correct a behavior in which certain permissions were selectable but had no impact to user permissions. These permissions have been made read only 
A defect has been corrected in which certain permissions were selectable but had no impact to user permissions. These permissions have been made read only.

----

### Correct a behavior in which ConnectPath custom monitoring and whisper coach may not work. This has been addressed by offering Amazon Connect native monitoring and barge 
A defect has been corrected in which ConnectPath custom monitoring and whisper coach may not work. This has been addressed by offering Amazon Connect native monitoring and barge.

----

### Correct a behavior in which ConnectPath custom monitoring and whisper coach may not be released if a user ends a contact during monitoring or whisper activities
A defect has been corrected in which ConnectPath custom monitoring and whisper coach may not be released if a user ends a contact during monitoring or whisper activities.

----

### Correct a behavior in which historical reports cannot be run and instead display an Error when the report period includes June 13th. This is a result of incorrect data received from AWS during the AWS Service Event in the Northern Virginia Region on June, 13th 2023
A defect has been corrected in which historical reports cannot be run and instead display an Error when the report period includes June 13th. This is a result of incorrect data received from AWS during the AWS Service Event in the Northern Virginia Region on June, 13th 2023.

----

### Correct a behavior in which MessageMedia based SMS messages may not be received by ConnectPath
A defect has been corrected in which MessageMedia based SMS messages may not be received by ConnectPath.

----

### Correct a behavior in which more than 1 post contact survey could not exist and/or editing an existing post contact survey would fail in error 
A defect has been corrected in which more than 1 post contact survey could not exist and/or editing an existing post contact survey would fail in error.

----

### Correct a behavior in which multiple questions may incorrectly skew the average of a post contact survey response 
A defect has been corrected in which multiple questions may incorrectly skew the average of a post contact survey response.

----

### Correct a behavior in which newly created users cannot log into ConnectPath
A defect has been corrected in which newly created users cannot log into ConnectPath. This issue was a transient issue from the Amazon Connect Streams SDK that was self-correcting without additional action being required.

----

### Correct a behavior in which post contact survey results did not roll up all queues when the queue summary option was selected 
A defect has been corrected in which post contact survey results did not roll up all queues when the queue summary option was selected.

----

### Correct a behavior in which the Amazon Connect instance administrator cannot log into ConnectPath
A defect has been corrected in which in which the Amazon Connect instance administrator cannot log into ConnectPath. This correction consists of a workaround with a permanent fix to be included in a future release.

----

### Correct a behavior in which the Engage tab is not available when a user is utilizing the native Amazon Connect CCP 
A defect has been corrected in which the Engage tab is not available when a user is utilizing the native Amazon Connect CCP.

----

### Correct a behavior in which the first message sent by a user in the Chat UI disappears from the Chat UI 
A defect has been corrected in which the first message sent by a user in the Chat UI disappears from the Chat UI.

----

### Correct a behavior in which the post contact survey was not correctly translating non-English labels
A defect has been corrected in which the post contact survey was not correctly translating non-English labels.

----

### Correct a behavior in which the post contact survey widget would only display data for the current day 
A defect has been corrected in which the post contact survey widget would only display data for the current day. This defect was corrected and subsequently rolled back after the release due to performance issues and will be evaluated for future implementation.

----

### Correct a behavior in which the redial button is populated with information that is truncated due to length 
A defect has been corrected in which the redial button is populated with information that is truncated due to length.

----

### Correct a behavior in which there was a spelling error present in the UI
A defect has been corrected in which there was a spelling error present in the UI.

----

### Correct a behavior in which updates to directory contacts are not reflected until users log out/log back in 
A defect has been corrected in which updates to directory contacts are not reflected until users log out/log back in.

----

### Correct behavior in which certain UI elements are not correctly rendered when Dark Mode is enabled 
A defect has been corrected in which certain UI elements are not correctly rendered when Dark Mode is enabled.

----

### Correct behavior in which scheduled reports may not be removed upon deletion or the schedule is not created upon update 
A defect has been corrected in which scheduled reports may not be removed upon deletion or the schedule is not created upon update.
----

### Remove a feature (Alexa integration) that was carried over from legacy ConnectPath (Dextr) and did not function in the new ConnectPath 
A feature previously added (Alexa integration) that was carried over from legacy ConnectPath (Dextr) was removed as it did not function in the new ConnectPath.

----

### Remove a feature (demo mode) that was carried over from legacy ConnectPath (Dextr) and did not function in the new ConnectPath
A feature previously added (demo mode) that was carried over from legacy ConnectPath (Dextr) was removed as it did not function in the new ConnectPath.

----

### Remove a feature in which calls abandoned while being routed to a user were counted as abandoned against the user instead of missed. This resulted in abandons being double counted. This feature will be added back in a future release, taking into account this scenario 
A feature previously added has since been removed based on customer feedback and as since been adjusted, based on customer feedback. Calls abandoned while being routed to a user were counted as abandoned against the user instead of missed and are now counted as abandoned_agent to indicate the caller abandoned the call while the call was being routed to the agent.

----
