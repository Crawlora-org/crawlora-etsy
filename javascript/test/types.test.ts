import { EtsyClient } from "../src/index.js";

const client = new EtsyClient({ apiKey: "test-key" });
void client.listing({"id": "sample"});
void client.request("etsy-listing", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("etsy-listing", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("etsy-listing", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.listing({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("etsy-listing", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("etsy-listing", {"id": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.listing();
