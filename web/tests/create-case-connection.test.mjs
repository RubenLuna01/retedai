import assert from "node:assert/strict";
import { afterEach, mock, test } from "node:test";
import { createCase } from "../lib/create-case.ts";

// Run with Node 22.18+ (native TypeScript support):
// node --test tests/create-case-connection.test.mjs
afterEach(() => mock.restoreAll());

test("sends only the agreed fields to the relative API and returns its ID", async () => {
  const fetchMock = mock.method(globalThis, "fetch", async () =>
    Response.json({ id: "case-123", status: "open" }, { status: 201 }));
  assert.deepEqual(await createCase({ title: "VPN issue", description: "Cannot connect to VPN", priority: "high", uiOnly: true }), { id: "case-123" });
  const [url, request] = fetchMock.mock.calls[0].arguments;
  assert.equal(url, "/api/cases");
  assert.equal(request.method, "POST");
  assert.equal(request.headers["content-type"], "application/json");
  assert.deepEqual(JSON.parse(request.body), { title: "VPN issue", description: "Cannot connect to VPN", priority: "high" });
});

const input = { title: "VPN issue", description: "Cannot connect to VPN", priority: "high" };
for (const [status, message] of [[401, /permission/], [403, /permission/], [422, /case details/], [500, /Could not create/], [502, /Could not create/]]) {
  test(`reports HTTP ${status} without relying on an error response format`, async () => {
    mock.method(globalThis, "fetch", async () => new Response("upstream error", { status }));
    await assert.rejects(createCase(input), message);
  });
}

test("reports an unavailable backend", async () => {
  mock.method(globalThis, "fetch", async () => { throw new TypeError("Failed to fetch"); });
  await assert.rejects(createCase(input), /Could not reach/);
});

for (const body of [{}, { id: null }, { id: 123 }, { id: " " }]) {
  test(`rejects an invalid success ID: ${JSON.stringify(body)}`, async () => {
    mock.method(globalThis, "fetch", async () => Response.json(body, { status: 201 }));
    await assert.rejects(createCase(input), /Check the case list before trying again/);
  });
}

test("does not treat non-JSON success as a created case", async () => {
  mock.method(globalThis, "fetch", async () => new Response("<html>proxy response</html>"));
  await assert.rejects(createCase(input), /unreadable response/);
});
