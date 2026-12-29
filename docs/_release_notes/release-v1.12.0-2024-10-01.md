---
title: "v1.12.0"
excerpt_separator: "<!--more-->"
collection: release_notes
permalink: /:categories/:title/
date: 2024-10-01
layout: single
toc: true
toc_sticky: true
categories:
- Release Notes
sidebar:
nav: "docs"
---

## ConnectPath Release Notes, October 2024

### Breaking Changes

----
N/A
 
### Major Features

----
### Add a feature in which Amazon Connect ACGR may be onboarded and managed from ConnectPath
A feature has been added in which Amazon Connect ACGR may be onboarded and managed from ConnectPath.

### Supporting Features

----
### Add a feature in which the old/new activity search icons are named to reflect their current state
A feature has been added in which the old/new activity search icons are named to reflect their current state.

----
### Add a feature that will add info for N/A agent and N/A queue entries in New Activity Search
CS0018797
A feature has been added in which N/A is used as a placeholder in the absence of an agent and/or queue value in the New Activity Search.

----
### Add a feature that will allow QuickSight "Pop-Out Dashboard" to be "Printed" to PDF (native capability of SDK)
A feature has been added in which QuickSight "Pop-Out Dashboard" can be "Printed" to PDF (native capability of SDK). Note that this requires allowlisting of the ConnectPath domain within your Quicksight instance.

----
### Add a feature that will present SLA metrics in historical report export
A feature has been added in which SLA metrics in have been included in the legacy historical report export under a new tab.

----
### Add a feature where a default guided flow will be opened lacking a defined guided flow
A feature has been added in which a default guided flow will be opened lacking a defined guided flow.

----
### Add a feature where all channels, all directions are supported for Dynamics integration
A feature has been added in which all channels, all directions are supported for Dynamics integration.

----
### Add a feature where Custom Links can be opened in ConnectPath
A feature has been added in which Custom Links can be opened in ConnectPath.

----
### Add a feature where in the Teams Integration Wizard: Change the way buttons behave + Steps styling issue
A feature has been added in which in the Teams Integration Wizard the button behavior and steps styling have had UI issues corrected.

----
### Add a feature where Outbound SMS creation errors are handled properly
A feature has been added in which Outbound SMS creation errors are handled properly.

----
### Add a feature where the “Teams login” popup is improved
A feature has been added in which the “Teams login” popup is improved.

----
### Add a feature where the user message is displayed in the team status drawer when using the Teams integration
A feature has been added in which the user message is displayed in the team status drawer when using the Teams integration.

----
### Add a feature where tooltips refer to correct references
A feature has been added in which tooltips refer to correct references in the Dynamics Wizard.

----
### Add a feature where when creating the integration, we need to wait until the SYNC is finished to show the "Login" button to sync the Team Status Drawer and show message
A feature has been added in which, when creating the integration, we need to wait until the SYNC is finished to show the "Login" button to sync the Team Status Drawer and show message.

----
### Add a feature where Wisdom has been renamed to Q
CS0023751
A feature has been added in which the Wisdom has been renamed to Q.

----
### Add a feature in which a check is added for when we are creating / updating the integration to verify that the correct permissions are granted (SMTP/TEAMS)
A feature has been added in which a check is added for when we are creating / updating the integration to verify that the correct permissions are granted (SMTP/TEAMS).

### Defects

----
### Correct a behavior in which certain errors in the Dynamics integration may result in a failure to proceed to next steps
A defect has been corrected where certain errors in the Dynamics integration (runtime) may result in a failure to proceed to next steps.

----
### Correct a behavior where a missed counter for External (ACD) is not incremented in Team Status Drawer when a task / SMS is sent
A defect has been corrected where a missed counter for External (ACD) is not incremented in Team Status Drawer when a task / SMS is sent.

----
### Correct a behavior where agent availability is not available for an emergency access user who has selected all queues
A defect has been corrected where agent availability is not available for an emergency access user who has selected all queues.

----
### Correct a behavior where agent is Unable to Dial Numbers from the Recent Activity Tab
CS0020519
A defect has been corrected where an agent is Unable to Dial Numbers from the Recent Activity Tab via click-to-call.

----
### Correct a behavior where Agent State Time reporting Not Consistent between Connect and ConnectPath Historical Reporting focusing on Legacy reporting
CS0011792,CS0022563
A defect has been corrected where Agent State Time reporting Not Consistent between Connect and ConnectPath Historical Reporting focusing on Legacy reporting.

----
### Correct a behavior where announcements do not load
A defect has been corrected where announcements do not load.

----
### Correct a behavior where contact attributes are not available to a script and if the value is not populated the modal to enter a value does not respond
CS0018101
CS0018101
A defect has been corrected where contact attributes are not available to a script and if the value is not populated the modal to enter a value does not respond.

----
### Correct a behavior where for CRM integrations, CRUD is not working
A defect has been corrected where, for CRM integrations, CRUD is not working.

----
### Correct a behavior where for Quicksight billing, the toggle is in the wrong position
A defect has been corrected where, for Quicksight billing, the toggle is in the wrong position under the instance settings after Quicksight has been deployed to the instance.

----
### Correct a behavior where Instance Admin can not see Agent Performance stats on Dashboard
A defect has been corrected where the Instance Admin can not see Agent Performance stats on Dashboard.

----
### Correct a behavior where logout doesn't clear cookie and subsequent login attempts may fail
A defect has been corrected where logout doesn't clear cookie and subsequent login attempts may fail.

----
### Correct a behavior where pagination of teams list does not allow searching
A defect has been corrected where pagination of teams list does not allow searching.

----
### Correct a behavior where pagination of teams list does not display contacts
A defect has been corrected where pagination of teams list does not display contacts.

----
### Correct a behavior where pagination of teams list does not display updates
A defect has been corrected where pagination of teams list does not display updates.

----
### Correct a behavior where personal activity is not loaded by moving listActivity -> listCtr outside Login
A defect has been corrected where personal activity is not loaded by moving listActivity -> listCtr outside Login.

----
### Correct a behavior where queue rebalancing might behave inconsistently
A defect has been corrected where queue rebalancing might behave inconsistently.

----
### Correct a behavior where team status drawer is not performant
A defect has been corrected where the team status drawer is not performant.

----
### Correct a behavior where the my queues dropdown does not resize based on the number of queues
A defect has been corrected where the my queues dropdown does not resize based on the number of queues.

----
### Correct a behavior where user gets a validation error when one creates or edits a Teams integration
A defect has been corrected where a user gets a validation error when one creates or edits a Teams integration.

----
### Correct a behavior where Warm Transfer while Monitoring is not dropping monitor when Agent ends the call
CS0020326
A defect has been corrected where Warm Transfer while Monitoring is not dropping monitor when Agent ends the call.

----
### Correct a behavior where when onboarding a new instance may fail if the default routing profile does not have a queue
A defect has been corrected where when onboarding a new instance may fail if the default routing profile does not have a queue.