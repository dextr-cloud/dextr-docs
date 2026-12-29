// Amazon Connect flow function: has this caller been given the "blocked" disposition in ConnectPath?
// Runtime: Node.js 24.x or 22.x. The AWS SDK for JavaScript v3 is part of the runtime, so nothing is bundled.
//
// Flow parameters (both required):
//   InstanceName        Your Amazon Connect instance alias
//   BlockedDisposition  The disposition name that marks a number as blocked
//
// Returns { response: "match" } when the number is blocked, otherwise { response: "nomatch" }.
// Any problem is thrown, so the flow takes the Error branch.
import { DynamoDBClient, QueryCommand } from "@aws-sdk/client-dynamodb";

const INDEX_NAME = "Disposition-CustomerEndpoint-index";

export const createHandler = (client) => async (event) => {
  const { InstanceName, BlockedDisposition } = event?.Details?.Parameters ?? {};
  if (!InstanceName || !BlockedDisposition) {
    throw new Error("Set the InstanceName and BlockedDisposition parameters in the flow block.");
  }

  // A caller who hides their number may arrive without an address.
  const phoneNumber = event.Details.ContactData?.CustomerEndpoint?.Address;
  if (!phoneNumber) return { response: "nomatch" };

  const { Count } = await client.send(
    new QueryCommand({
      TableName: `dextr-${InstanceName}`,
      IndexName: INDEX_NAME,
      KeyConditionExpression: "#disposition = :disposition AND #endpoint = :endpoint",
      ExpressionAttributeNames: { "#disposition": "Disposition", "#endpoint": "CustomerEndpoint" },
      ExpressionAttributeValues: {
        ":disposition": { S: BlockedDisposition },
        ":endpoint": { S: phoneNumber },
      },
      Limit: 1,
    })
  );

  return { response: Count > 0 ? "match" : "nomatch" };
};

export const handler = createHandler(new DynamoDBClient({}));
