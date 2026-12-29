---
title: "ConnectPath APIs"
permalink: /api/
layout: single
toc: true
toc_sticky: true
sidebar:
  nav: "docs"
---

Use the ConnectPath APIs to manage users and directory entries from your own systems.

| API | What you can do | OpenAPI file | Postman collection |
|---|---|---|---|
| [Users](#users-api) | Create, find, update and delete users | [user-api.json](./api/user-api/user-api.json) | [Users collection](./api/Users.postman_collection.json) |
| [Directory](#directory-api) | Create, find, update and delete directory entries | [directory-api.json](./api/directory-api/directory-api.json) | [Directory collection](./api/ContactsDirectory.postman_collection.json) |

## Before you start

- You need edit permission for **Integrations** to create, see or delete tokens. See [Permission Groups](/Permission-Groups/).
- A token acts as the user who created it. Directory entries that you create with the token belong to that user. For a system integration, create the token from an account that will stay active.
- The Users API can't create or update users if your instance uses SAML sign-in.

## Create a token

1. Go to **Settings** > **Addons** > **Integrations / Extensions**.
2. On the **External API** card, choose **View**.
3. Choose **Add New Token**.
4. Enter a **Title** that says what the token is for.
5. Choose a **Lifetime**: **90 days** or **365 days (long-lived)**.
6. Save, and copy the token now. ConnectPath doesn't show it again.

Keep the token in a password manager or a secrets store. Don't put it in source code or send it by email.

The list shows when each token was created, who created it, and when it expires. Create a new token before the old one expires, change your systems to use it, and then delete the old one.

To cancel a token, delete it from the list. It can keep working for up to 5 minutes.

## Send a request

**Address.** The same window shows your **Regional API Endpoint**. Replace `REGION` below with the AWS Region of your ConnectPath instance:

```
https://external.REGION.api.dextr.cloud/flex/api/
```

**Token.** Send your token in the `Authorization` header of every request. You can send it alone or after the word `Bearer`.

This example lists your users:

```bash
curl "https://external.us-east-1.api.dextr.cloud/flex/api/user" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Users API

| Request | What it does |
|---|---|
| `GET /api/user/getparameters` | Lists routing profiles and permission groups with their IDs |
| `GET /api/user` | Lists users. Add `?Username=` to find one by exact username. |
| `GET /api/user/{username}` | Gets one user |
| `POST /api/user` | Creates a user, or updates one if you send `Id` |
| `POST /api/user/batch` | Creates several users |
| `DELETE /api/user/{id}` | Deletes a user. Use the user's `Id`, not the username. |

In an address, encode special characters. For example, write `@` as `%40`.

### Create a user

Your Amazon Connect instance must have a security profile named `Agent`. New users get this security profile.

1. Call `GET /api/user/getparameters` and copy the IDs of the routing profile and the permission group.
2. Send the user:

```bash
curl -X POST "https://external.us-east-1.api.dextr.cloud/flex/api/user" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Username": "ana.lopez@example.com",
    "Password": "TEMPORARY_PASSWORD",
    "IdentityInfo": {
      "FirstName": "Ana",
      "LastName": "Lopez",
      "Email": "ana.lopez@example.com"
    },
    "PhoneConfig": {
      "PhoneType": "SOFT_PHONE",
      "AutoAccept": false,
      "AfterContactWorkTimeLimit": 30
    },
    "RoutingProfileId": "ROUTING_PROFILE_ID",
    "PermissionGroupId": "PERMISSION_GROUP_ID"
  }'
```

| Field | Required | Type | Notes |
|---|---|---|---|
| `Username` | Yes | Text | |
| `Password` | Yes | Text | Must meet the Amazon Connect password rules |
| `IdentityInfo` | Yes | Object | `FirstName`, `LastName`, `Email` and `Mobile`, all as text |
| `PhoneConfig` | Yes | Object | See below |
| `RoutingProfileId` | Yes | Text | From `getparameters` |
| `PermissionGroupId` | Yes | Text | From `getparameters` |

`PhoneConfig` has these fields:

| Field | Type | Notes |
|---|---|---|
| `PhoneType` | Text | `SOFT_PHONE` or `DESK_PHONE` |
| `DeskPhoneNumber` | Text | Needed for `DESK_PHONE`, such as `+15555550100`. For `SOFT_PHONE`, leave it out. |
| `AutoAccept` | True or false | |
| `AfterContactWorkTimeLimit` | Number | Seconds |

The request fails if you send a field that isn't in the first table. The response includes the new user's `Id`. Save it, because you need it to update or delete the user.

After you create a user, check their permission group in [Users](/users/).

### Update a user

Send `Id`, `Username` and only the fields you want to change:

```json
{
  "Id": "USER_ID",
  "Username": "ana.lopez@example.com",
  "RoutingProfileId": "ROUTING_PROFILE_ID"
}
```

- Don't send `Password` in an update.
- After the update, check the user in Amazon Connect. A `200` response doesn't prove that Amazon Connect accepted every change.

### Create several users

Send a list of users to `POST /api/user/batch`. Each user has the same fields as in [Create a user](#create-a-user). Then [check the batch](#check-a-batch).

Use a batch only to create users. To update users, send one request for each.

## Directory API

| Request | What it does |
|---|---|
| `GET /api/directory` | Lists global entries and your own entries. Add `?Name=` or `?WorkPhone=` to find an exact match. |
| `GET /api/directory/{id}` | Gets one of your own entries |
| `POST /api/directory` | Creates an entry, or updates one if you send `Id` |
| `POST /api/directory/batch` | Creates several entries |
| `DELETE /api/directory/{id}` | Deletes one of your own entries |

"Your own" means entries that belong to the user who created the token. In a `WorkPhone` search, write the plus sign as `%2B`.

### Create an entry

```bash
curl -X POST "https://external.us-east-1.api.dextr.cloud/flex/api/directory" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Name": "Reception",
    "WorkPhone": "+15555550100",
    "Email": "reception@example.com",
    "IsGlobal": true
  }'
```

| Field | Required | Type | Notes |
|---|---|---|---|
| `Name` | Yes | Text | Must be unique in your instance |
| `WorkPhone` | Yes | Text | A plus sign and 11 to 15 digits. Must be unique in your instance. |
| `CellPhone` | No | Text | |
| `HomePhone` | No | Text | |
| `Email` | No | Text | Must be a valid email address |
| `IsGlobal` | No | True or false | `true` shows the entry to everyone. `false` shows it only to the user who created the token. The default is `true`. |

Field names are case-sensitive. The request fails if you send any other field.

The response doesn't include the entry's ID. To get it, search for the entry with `GET /api/directory`.

### Update an entry

Send the `Id` with the fields you want to change. Always include `Name` and `WorkPhone`, even if they stay the same.

### Create several entries

Send a list of entries to `POST /api/directory/batch`. Then [check the batch](#check-a-batch).

Set `IsGlobal` on every entry. In a batch it has no default, and entries without it are visible only to the user who created the token.

## Check a batch

A batch runs in the background. The first response gives you a `BatchId`:

```json
{
  "BatchStatus": "Pending",
  "BatchId": 1767225600000,
  "BatchType": "user",
  "InstanceId": "YOUR_INSTANCE_ID"
}
```

Call `GET /api/batch/{BatchId}` every few seconds until `Status` changes from `Processing` to `Completed`. Then check the result:

| Field | What it shows |
|---|---|
| `Summary` | How many entries worked (`successCount`), failed (`failureCount`) and were in the batch (`totalCount`) |
| `FailedResults` | The entries that failed, with the reason |
| `CompletedResuts` | The entries that worked. The name is spelled this way in the response. |

`Completed` means that the batch has finished, not that every entry worked. To list all your batches, call `GET /api/batch`.

## Errors

| Status | What it means | What to do |
|---|---|---|
| `400` | The request isn't valid, a name or number is already in use, or Amazon Connect didn't accept the user | Read `message`, `errors` or `error` in the response |
| `401` | The token is missing, wrong, expired or deleted | Check the `Authorization` header, or create a new token |
| `404` | The user, entry or batch doesn't exist, or the entry belongs to another user | Check the ID |
| `500` | The request failed. A batch also returns this if its body isn't valid. | Check the request, then try again |

A `400` response for a body that isn't valid looks like this:

```json
{
  "message": "Invalid Request",
  "errors": [
    {
      "errorType": "required",
      "message": "must have required property 'WorkPhone'"
    }
  ]
}
```

If a request keeps failing, contact [ConnectPath support](mailto:connectpathsupport@cloudhesive.com) with the time, the address and the response. Don't send your token.

## Use the OpenAPI files and Postman collections

**Postman.** Import a collection, open its variables, and set `region` and `token`. The requests that create, update or delete change your live instance.

**OpenAPI.** Both files use OpenAPI 3.0. You can open them in any tool that supports it. To read one in your browser, open our [copy of Swagger Editor](./api/swagger/index.html) and import the file.
