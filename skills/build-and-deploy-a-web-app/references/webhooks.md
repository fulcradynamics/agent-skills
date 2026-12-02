# Fulcra webhooks

Fulcra can POST to the app whenever a record is written, so the app can react to new
data in the background instead of only when someone has it open. Use this when the plan
needs work triggered by data the user (or their devices and agents) records elsewhere:
processing or rendering each new record, keeping a derived file or summary current, or
notifying. Skip it when the app only reads data while the user is looking at it.

## Plan

A webhook delivery carries the record but no user token, so any Fulcra call the app
makes in response (writing a file, recording a result) needs a server-side credential.
The template keeps only a browser session, so plan for:

- **Who the work runs as.** Usually one owner: the account that deploys the app. The
  owner grants `offline_access` once, and the server keeps the refresh token as a
  server-only env var, exchanging it for an access token when a delivery arrives. Check
  that the app's sign-in client doesn't rotate refresh tokens (refresh twice with the
  same token; a rotating client returns a new one each time and rejects reuse). A
  rotated token can't be saved back, so escalate rather than work around it.
- **What triggers it.** A custom data type the app creates (e.g. one record per job),
  or existing types the user already records to. Note the type IDs in the spec.
- **Who subscribes.** Usually you: once the receiver is deployed, create the
  subscription with the owner's CLI login (below), so the user has nothing to do. If
  the user would rather manage it themselves, they can create it in the Fulcra portal's
  Webhooks page instead. Either way the subscription's signing secret must match the
  app's.

Put the webhook receiver and the background work in their own feature milestone, after M1.

## Subscribe

`uvx fulcra-api webhook events` lists events and their filter arguments. Today there is
one, `record.write`, filtered by `data_types`, `tags` (tag UUIDs) and `sources`.

Once the receiver is deployed, subscribe as the owner from the app's root directory. The
CLI generates the signing secret and prints it once; send it straight to `.env`:

```bash
uvx fulcra-api webhook create --url "https://<domain>/api/webhook" --event record.write \
  --arguments '{"data_types": ["Event/<UUID>"]}' |
  jq -r '"WEBHOOK_SECRET=\(.secret)"' >> .env
```

Then redeploy so the app has the secret; deliveries that arrive first fail verification
and are retried. `uvx fulcra-api webhook list` shows the subscription and its ID (never
the secret); record the ID with the app's other resources. Creating the same URL, event
and arguments again refreshes that subscription and replaces its secret. To change
anything else, `webhook delete <id>` and create another.

If the user subscribes in the portal instead, they need the URL, type ID and secret:
show them on an owner-only page whose check is validated by Fulcra (e.g.
`user/v1alpha1/info` with the caller's token), not only the token's unverified claim,
and have them paste the app's secret rather than the one the portal generates. A
secret you supply that starts with `whsec_` must be valid, padded base64: Fulcra decodes
it strictly and otherwise signs with the literal string.

## Receive

Fulcra POSTs JSON `{"eventId", "name", "timestamp", "data": {"data_type", "record"}}`,
with the whole record, signed per [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md):
`webhook-id`, `webhook-timestamp` and `webhook-signature: v1,<base64 HMAC-SHA256 of
"<id>.<timestamp>.<raw body>">`. The key is the secret's bytes, or for a `whsec_`
secret its base64-decoded bytes.

- Exempt the route from the template's same-origin check in `hooks.server.js`; the
  signature authenticates it.
- Verify over the raw body with a constant-time compare, accept any of several
  space-separated signatures, reject timestamps more than five minutes off, and answer
  `401` otherwise.
- Answer `2xx` within a few seconds (Fulcra waits 10 s) and do slow work afterwards with
  `waitUntil` from `@vercel/functions`. Non-2xx responses are retried with backoff;
  `410` or `413` stops retries. Work that fails after a `2xx` is not retried, so log it.
- Deliveries can repeat: key outputs by record ID so a retry overwrites, not duplicates.
- File store paths start with `/` (`/<app>/<record-id>.png`).

## Evaluate

- Unsigned and tampered requests get `401` and change nothing.
- Send a correctly signed delivery for a real record and check the output appears.
- With the real subscription in place, write a record with the CLI and check the output
  appears within the expected time. If nothing arrives, compare the subscription's
  secret with the deployed one before debugging the code.
