# AI WhatsApp Reply Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An AI that answers every WhatsApp customer on +60 11-7115531 (sales and CS) from the owner's playbook, sends images, takes COD/transfer orders, hands over to staff, records everything, and improves weekly with owner approval, while staff keep using the WhatsApp Business phone app.

**Architecture:** One TypeScript service behind a low-cost coexistence BSP (360dialog). The BSP posts Cloud-API-format webhooks; the service stores them in Postgres, runs a Claude tool-use loop (Messages API, manual loop) that reads owner material synced from Google Docs/Drive, replies through the BSP, and mirrors records to a Google Sheet. A small server-rendered admin page covers orders, J&T export, AI toggles and weekly suggestions.

**Tech Stack:** Node 22, TypeScript (ESM), Fastify, `pg` + plain SQL migrations, Vitest, `@anthropic-ai/sdk`, `googleapis` (service account), `zod`, `exceljs` (J&T file). Hosted on Railway (service + Postgres).

**Spec:** `docs/superpowers/specs/2026-12-17-ai-whatsapp-reply-design.md`

## Global Constraints

- All accounts and files for this project are under **agrhypermarket@gmail.com (Drive connector "AGR HQ")**. The owner does every sign-up and login; workers list what is needed and never create accounts.
- Code lives in a **new repository** (not video-agent). Plan and spec are copied there in Task 1.
- Language of everything customer- or owner-facing: casual Malay (BM santai); reply in English if the customer writes English.
- AI never states a price, promo, stock, delivery date or policy that is not in Buku Info. Missing fact → `handover`, never guess.
- Prices/totals are computed by code from the Buku Info package table (codes `P1`–`P4`), never taken from model text.
- AI never messages a customer first; only replies inside WhatsApp's 24-hour window.
- Staff message from the phone (`smb_message_echoes`) pauses AI for that customer for **12 hours** since the last staff message.
- Every reply answers the customer's actual question first, then one question to move the Playbook forward; 2–3 short lines; no empty "ok / sambung / sekejap ya" replies.
- Order statuses: `baru` → `resit_diterima` → `dah_bayar` | `sedia_pos` (COD) → `dah_pos` → `selesai` | `gagal_cod`. Customer status `lead` → `dah_beli` when transfer is `dah_bayar` or COD is `selesai`.
- "Hilang" threshold: **3 days** without customer reply after a price/offer.
- Claude models come from env `MODEL_REPLY` and `MODEL_REVIEW`, both default `claude-opus-5-5`; the owner chooses whether to set a cheaper model (see cost note in Task 6).
- **Split test (owner requirement):** before committing to a monthly AI cost, run 3–4 days with half of new customers on `MODEL_REPLY` (variant A) and half on `MODEL_REPLY_B` (variant B), office hours only, then compare orders per variant. Anthropic account runs on prepaid credit with a monthly spend limit set by the owner; when credit runs out the AI stops and chats still reach the phone app. Opus 5.5 rules: no `thinking: disabled`, no forced `tool_choice` (use `auto` + `strict: true`), set `output_config.effort` explicitly, send `betas: ["server-side-fallback-2026-07-01"], fallbacks: "default"`, check `stop_reason` (`refusal`) before reading content.
- Messages API chosen over Managed Agents: short request/response turns, tools are our own DB calls, no sandbox needed.
- Secrets only in Railway environment variables; nothing secret in the repo. Admin behind login. Customer phone/address never sent anywhere except WhatsApp, the DB, the Sheet and J&T file.

## Review Focus

1. **Customer sends 3 messages in a row** ("hai" / "brp harga" / "cod boleh?") → one reply that answers all, not three replies. (Task 5: 8-second debounce test.)
2. **Same webhook delivered twice** → stored once, answered once. (Task 3: idempotency test.)
3. **Customer edits the order after the summary** ("eh tukar 1 botol je") → new summary, no order saved until a fresh "ya". (Task 7 test.)
4. **Staff replies from the phone while the AI is mid-reply** → AI reply is dropped if a staff echo arrived after the customer message. (Task 8 race test.)
5. **Owner leaves a price blank or breaks the package table** → sync keeps the last good version, admin shows a red warning, AI never quotes a blank price. (Task 4 test.)

---

## Phase 0 — Owner setup (no code; owner does the logins)

Give the owner this list in BM, one item at a time, and wait for "dah" on each. Record IDs in Railway env, never in the repo.

| # | Owner does (all with agrhypermarket@gmail.com (Drive connector "AGR HQ")) | We need back |
|---|---|---|
| 0.1 | ✅ Done 2026-12-17: templates created in AGR HQ Drive (agrhypermarket@gmail.com), folder id `1jvoMGUhoYrW30YGwdSafTIGzBK_YNk80` (1. Buku Info with "Iklan" table, 2. Playbook Sales, 3. Soalan Ujian AI, Gambar/) | `DRIVE_FOLDER_ID` |
| 0.2 | Fill Buku Info, Playbook, Soalan Ujian, upload images | Doc/folder IDs |
| 0.3 | Create a GitHub repo for the system (worker offers it via the repo-offer tool) | repo name |
| 0.4 | Google Cloud: create project, enable Docs/Drive/Sheets APIs, create service account + JSON key; share the "AI WhatsApp – Bahan" folder and a new Sheet "AI WhatsApp – Rekod" with the service account email (Editor) | `GOOGLE_SA_JSON`, `SHEET_ID`, `DRIVE_FOLDER_ID` |
| 0.5 | Anthropic Console (platform.claude.com): sign up, add billing, create API key | `ANTHROPIC_API_KEY` |
| 0.6 | Railway: sign up, add Postgres | `DATABASE_URL` |
| 0.7 | Disconnect the number from SleekFlow; sign up 360dialog, onboard 011-7115531 with **coexistence** (keep the phone app); confirm monthly price | `D360_API_KEY` |
| 0.8 | In WhatsApp Manager create utility template `staf_alert` (BM, 3 variables: name, reason, link) and wait for approval | template name |
| 0.9 | Staff phone numbers for alerts; admin passwords for 1–2 staff | `STAFF_NUMBERS`, `ADMIN_USERS` |

---

### Task 1: Repository scaffold, config, database

**Files:**
- Create: `package.json`, `tsconfig.json`, `vitest.config.ts`, `.env.example`, `src/config.ts`, `src/db.ts`, `migrations/001_init.sql`, `scripts/migrate.ts`, `src/server.ts`, `docs/` (copy spec + this plan)
- Test: `test/config.test.ts`, `test/db.test.ts`

**Interfaces:**
- Produces: `loadConfig(env: NodeJS.ProcessEnv): Config` (zod-validated; fields `databaseUrl, d360ApiKey, anthropicApiKey, modelReply, modelReview, googleSaJson, sheetId, driveFolderId, staffNumbers: string[], adminUsers: {user, passHash}[], publicBaseUrl, aiPauseHours=12, debounceMs=8000, hilangDays=3, modelReplyB?: string, splitPercentB=0 (0–100), aiHours?: "HH:MM-HH:MM" (Asia/Kuala_Lumpur; outside it replyTo stays silent)`); `db: { query<T>(sql, params): Promise<T[]>, tx<T>(fn): Promise<T> }`; `buildServer(deps): FastifyInstance` with `GET /health → {ok:true}`.
- Tables (001_init.sql): `customers(phone pk, name, status, variant char(1) default 'A', ai_on bool default true, ai_paused_until timestamptz, first_ad_ref jsonb, created_at)`, `messages(id text pk /* wa message id */, phone, direction in|out|staff, kind text, body text, media_id, referral jsonb, ts, processed bool)`, `orders(id serial, phone, package_code, qty, name, address, postcode, state, payment cod|transfer, amount_sen int, status, tracking, created_at, updated_at)`, `pending_orders(phone pk, summary jsonb, sent_at)`, `handovers(id, phone, reason, created_at, resolved_at)`, `material_versions(id, kind, content jsonb, ok bool, error text, fetched_at)`, `images(name pk, drive_id, wa_media_id, mime, updated_at)`, `outcomes(phone, conversation_start, outcome jadi|hilang|diserah, tagged_at)`, `suggestions(id, week, text, evidence jsonb, state pending|lulus|tolak, decided_at)`, `lessons(id, text, source_suggestion, active bool)`, `examples(id, phone, transcript text, source staff|owner, active bool)`.

- [ ] Step 1: Test `loadConfig` rejects a missing `DATABASE_URL` and defaults `modelReply` to `"claude-opus-5-5"`, `aiPauseHours` to 12.
- [ ] Step 2: Run `npx vitest run test/config.test.ts` → FAIL.
- [ ] Step 3: Implement `src/config.ts`, `src/db.ts`, migration runner (`npm run migrate` applies `migrations/*.sql` once, tracked in `schema_migrations`).
- [ ] Step 4: Test (against a throwaway Postgres via `DATABASE_URL_TEST`) that migrate is idempotent and `GET /health` returns `{ok:true}`. Run → PASS.
- [ ] Step 5: Commit `scaffold service, config and schema`.

### Task 2: WhatsApp client (send text, image, template)

**Files:** Create `src/wa/client.ts`; Test `test/wa/client.test.ts`

**Interfaces:**
- Produces: `class WaClient { constructor(apiKey: string, fetchFn = fetch); sendText(to: string, text: string): Promise<string /*wa id*/>; sendImage(to: string, mediaId: string, caption?: string): Promise<string>; uploadMedia(bytes: Buffer, mime: string): Promise<string /*media id*/>; sendTemplate(to: string, name: string, lang: "ms", params: string[]): Promise<string> }`. Base URL `https://waba-v2.360dialog.io`, header `D360-API-KEY`, Cloud API body shape (`messaging_product: "whatsapp"`).

- [ ] Step 1: Tests with a fake `fetchFn` assert URL, header, and JSON body for each method, and that a non-2xx throws `WaError` with the status.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `whatsapp client via 360dialog`.

### Task 3: Webhook ingest

**Files:** Create `src/wa/webhook.ts`, `src/wa/parse.ts`; Modify `src/server.ts`; Test `test/wa/parse.test.ts`, `test/wa/webhook.test.ts`, fixtures `test/fixtures/*.json` (text, image, referral/CTWA, smb_message_echoes, status, voice)

**Interfaces:**
- Produces: `parseWebhook(body: unknown): Inbound[]` where `Inbound = {id, phone, direction: "in"|"staff", kind: "text"|"image"|"audio"|"sticker"|"other", body?: string, mediaId?: string, referral?: {sourceId?: string, headline?: string, body?: string, sourceUrl?: string}, ts: Date}`; statuses are ignored. `POST /webhook` stores each `Inbound` with `INSERT … ON CONFLICT (id) DO NOTHING`, upserts the customer (sets `first_ad_ref` if empty and referral present; on first insert assigns `variant = assignVariant(phone, splitPercentB)` from Task 13, fixed for that customer forever), and for `direction:"staff"` sets `ai_paused_until = ts + aiPauseHours`; then calls `scheduler.notify(phone)` (Task 5) for `"in"` only. Responds 200 within the request.

- [ ] Step 1: Parser tests for each fixture, including referral fields and echo → `direction:"staff"`.
- [ ] Step 2: Webhook test: posting the same payload twice inserts one row and calls `notify` once (Review Focus 2); an echo sets the pause and does not call `notify`.
- [ ] Step 3: Run → FAIL. Step 4: Implement. Step 5: Run → PASS.
- [ ] Step 6: Commit `webhook ingest with idempotency and staff echo pause`.

### Task 4: Owner material sync (Docs, Drive images)

**Files:** Create `src/material/google.ts`, `src/material/parse.ts`, `src/material/sync.ts`; Test `test/material/parse.test.ts`, fixtures from the Drive Markdown export of the templates

**Interfaces:**
- Produces: `type Package = {code: "P1"|"P2"|"P3"|"P4"|string, name, contents, priceSen: number, postSmSen: number, postSsSen: number, cod: boolean}`; `type Material = {bukuInfoText: string, playbookText: string, packages: Package[], adMap: {keyword: string, code: string}[], imageNames: string[], version: number}`; `parsePackages(markdown: string): Package[]` (throws `MaterialError` on a blank/non-numeric price or duplicate code); `parseAdMap(markdown): …`; `syncMaterial(): Promise<{ok: boolean, error?: string}>` stores a `material_versions` row; on error keeps the last `ok` version active; `currentMaterial(): Promise<Material>`; image sync downloads new/changed files in the Drive "Gambar" folder and `uploadMedia`s them, caching `wa_media_id` in `images`. Runs every 5 minutes and on admin "Refresh".

- [ ] Step 1: Tests: a filled package table parses to sen values (`"RM99"` → `9900`); a blank price throws `MaterialError` naming the row (Review Focus 5); the "____" placeholders are treated as blank.
- [ ] Step 2: Test: `syncMaterial` with a broken doc returns `{ok:false}` and `currentMaterial()` still returns the previous version.
- [ ] Step 3: Run → FAIL. Step 4: Implement (Drive export as text/markdown via `files.export`). Step 5: Run → PASS.
- [ ] Step 6: Commit `material sync with last-good fallback`.

### Task 5: Per-customer scheduler (debounce + single worker)

**Files:** Create `src/engine/scheduler.ts`; Test `test/engine/scheduler.test.ts`

**Interfaces:**
- Produces: `class Scheduler { constructor(run: (phone: string) => Promise<void>, debounceMs: number); notify(phone: string): void }` — waits `debounceMs` after the last `notify` for that phone, then calls `run(phone)` once; never runs two `run`s for the same phone concurrently; a `notify` during a run schedules one more run after it.

- [ ] Step 1: Fake-timer tests: three `notify` calls 2 s apart → one `run` 8 s after the last (Review Focus 1); notify during a run → exactly one follow-up run.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `per-customer debounce scheduler`.

### Task 6: Conversation engine (Claude tool loop)

**Files:** Create `src/engine/prompt.ts`, `src/engine/tools.ts`, `src/engine/reply.ts`; Test `test/engine/prompt.test.ts`, `test/engine/reply.test.ts`

**Interfaces:**
- Consumes: `currentMaterial()` (Task 4), `WaClient` (Task 2), DB.
- Produces: `buildSystem(m: Material, lessons: string[], examples: string[]): Anthropic.TextBlockParam[]` — stable order, last block `cache_control: {type:"ephemeral"}`; contains the reply rules from Global Constraints verbatim in BM. `buildMessages(history: MessageRow[], customer: CustomerRow, orders: OrderRow[], adProduct?: string): Anthropic.MessageParam[]` — customer facts and ad product go in the latest user turn, not in `system` (keeps cache). `replyTo(phone: string): Promise<void>` — loads unprocessed inbound messages, skips if `ai_on=false`, paused, or an open handover; runs the manual tool loop (max 6 iterations) with `tool_choice: {type:"auto"}`, `output_config: {effort: "low"}`, adaptive thinking, fallbacks default; marks inbound processed.
- Tools (all `strict: true`): `send_text({text})`, `send_image({name})` (name must be in `imageNames`, else tool error), `lookup_orders({})`, `propose_order({package_code, qty, name, phone, address, postcode, state, payment})` (Task 7), `handover({reason})` (Task 8). Final assistant text without `send_text` is not sent.
- Model per customer: `variant === 'B' && modelReplyB ? modelReplyB : modelReply`; every Claude call logs `{phone, variant, model, input_tokens, output_tokens, cache_read_input_tokens}` to table `ai_usage` (add in this task's migration `002_usage.sql`).
- Ad product: `adProduct = adMap.find(keyword in referral.headline/body)?.code ?? referral.headline`.
- Guard: any `send_text` containing `RM\d` whose amount is not one of the package prices, post fees or computed totals is blocked and turned into `handover("harga tak sepadan")`.
- Cost note for the owner (BM, in the handover message of this task): at ~1,200 AI calls/day the default `claude-opus-5-5` costs roughly RM2,500–3,500/month; `claude-sonnet-5-5` roughly RM1,200–1,700; `claude-haiku-5-5` roughly RM100–200. Measure on the Soalan Ujian set (Task 11) and let the owner pick `MODEL_REPLY`.

- [ ] Step 1: Prompt tests: system block bytes identical across two calls with different customers (cache-stable); ad headline "PROMO 2 BOTOL RM99" with adMap `{keyword:"2 BOTOL", code:"P2"}` yields `adProduct "P2"` in the user turn.
- [ ] Step 2: Reply tests with a fake Anthropic client: a `send_image` with an unknown name returns `is_error` and no WhatsApp call; a `send_text` quoting "RM79" when no price is 79 → no send, handover created; a refusal `stop_reason` → handover, no send; paused customer → no API call.
- [ ] Step 3: Run → FAIL. Step 4: Implement with `@anthropic-ai/sdk` `client.beta.messages.create`. Step 5: Run → PASS.
- [ ] Step 6: Commit `claude reply engine with guarded tools`.

### Task 7: Order flow (summary → "ya" → order)

**Files:** Create `src/orders/orders.ts`; Modify `src/engine/tools.ts`; Test `test/orders/orders.test.ts`

**Interfaces:**
- Produces: `priceOrder(m: Material, code: string, qty: number, state: string, payment: "cod"|"transfer"): {amountSen: number, lines: string[]}` (SM vs SS post by state: Sabah, Sarawak, Labuan → SS); `proposeOrder(phone, input): Promise<string /*summary text sent*/>` — validates postcode `^\d{5}$`, package exists, `cod` allowed for that package; stores `pending_orders` and sends the summary ending "Balas “ya” untuk sahkan."; `confirmIfYes(phone, text): Promise<OrderRow|null>` — called by `replyTo` before the model: if a pending order exists and text matches `^(ya|yes|y|betul|ok sahkan|confirm)\b` (case-insensitive), creates the order (`sedia_pos` for COD, `baru` for transfer), deletes the pending row, and sends the fixed thank-you line from Playbook Langkah 7; any other text clears nothing (the model may call `propose_order` again, replacing the pending row).

- [ ] Step 1: Tests: P2 ×1 COD to Kajang = 9900 sen; to Kota Kinabalu adds SS post; "ya" creates one order with status `sedia_pos`; "eh tukar 1 botol je" leaves no order and the next `propose_order` replaces the pending summary (Review Focus 3); a second "ya" with no pending → `null`.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `order summary and confirmation`.

### Task 8: Handover, pause and staff alerts

**Files:** Create `src/handover/handover.ts`; Modify `src/engine/reply.ts`; Test `test/handover/handover.test.ts`

**Interfaces:**
- Produces: `handover(phone, reason): Promise<void>` — inserts `handovers`, sends the customer one line from Playbook §4 style ("Saya serahkan kepada team kami…"), sends template `staf_alert` to each `STAFF_NUMBERS` with `[name, reason, publicBaseUrl + "/admin/c/" + phone]`; open handover keeps AI silent until resolved in admin or a staff echo arrives (echo resolves it). Inbound receipt image while an order is `baru` → order `resit_diterima` + staff alert "Resit diterima". Voice note → reply asking to type + no handover.
- Race guard in `replyTo`: right before each WhatsApp send, re-read `ai_paused_until` and the newest staff message; if a staff message is newer than the customer message being answered, drop the send (Review Focus 4).

- [ ] Step 1: Tests: handover sends customer line + one template per staff number; staff echo after the inbound but before send → zero AI sends; receipt image moves order to `resit_diterima`.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `handover, staff alerts and send race guard`.

### Task 9: Admin page

**Files:** Create `src/admin/auth.ts`, `src/admin/routes.ts`, `src/admin/views.ts`, `src/admin/jnt.ts`; Test `test/admin/*.test.ts`

**Interfaces:**
- Produces routes (session cookie login from `ADMIN_USERS`, bcrypt): `GET /admin` (open handovers in red, today's orders), `GET /admin/orders?status=`, `POST /admin/orders/:id/paid` (`dah_bayar`, customer → `dah_beli`), `POST /admin/orders/:id/status`, `POST /admin/jnt/export` (ticked ids → `.xlsx` in J&T bulk-upload column order; columns kept in `src/admin/jnt.ts` as a single array the owner can update from J&T's current template; sets `dah_pos` only after tracking paste), `POST /admin/jnt/tracking` (paste "order id, tracking" lines), `GET /admin/c/:phone` (history read-only + AI on/off + resolve handover), `POST /admin/refresh-material`, `GET/POST /admin/suggestions` (Task 10). Mobile-first HTML, BM labels, 44px buttons.

- [ ] Step 1: Tests: unauthenticated → 302 to login; mark paid updates order and customer; export returns an xlsx whose header row equals the `JNT_COLUMNS` array and one row per ticked order; tracking paste sets `dah_pos` + tracking.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `admin page with orders and J&T export`.

### Task 10: Google Sheet mirror and learning loop

**Files:** Create `src/sheet/mirror.ts`, `src/learn/outcomes.ts`, `src/learn/review.ts`; Test `test/sheet/mirror.test.ts`, `test/learn/*.test.ts`

**Interfaces:**
- Produces: `mirrorAll(): Promise<void>` — rewrites tabs `Customer`, `Order`, `Chat (30 hari)` every 5 min (batch `values.update`, values as RAW strings so phones/postcodes keep leading zeros). `tagOutcomes(now: Date)` — `jadi` if an order was created, `diserah` if a handover happened, `hilang` if last outbound contained a package price and no inbound for `hilangDays`. `weeklyReview(weekStart: Date)` — Sunday 21:00 MYT; sends last week's tagged transcripts (phones masked) to `MODEL_REVIEW` with `effort: "high"`, structured output `{suggestions: {text: string, evidence_phones: string[]}[]}` (max 5), stores as `pending`; sends staff template "Laporan mingguan sedia". Admin Lulus → `lessons` row active (fed to `buildSystem`); Tolak → stored only. Staff replies from handed-over chats that later became `jadi` are stored in `examples` as candidates; owner activates them in admin. Every lesson/example can be deactivated (undo).

- [ ] Step 1: Tests: phone `0123456789` written to the Sheet stays `0123456789`; outcome tagging on three fixture conversations gives `jadi`, `hilang`, `diserah`; approving a suggestion makes its text appear in `buildSystem` output, rejecting does not.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `sheet mirror and supervised weekly learning`.

### Task 11: Test-set runner (go-live gate)

**Files:** Create `scripts/eval.ts`, `src/eval/judge.ts`; Test `test/eval/judge.test.ts`

**Interfaces:**
- Produces: `npm run eval -- --models claude-haiku-5-5,claude-sonnet-5-5,claude-opus-5-5` — reads "3. Soalan Ujian AI" rows, runs each question once per model through `replyTo` with a fake WaClient (captures sends, no real messages), then checks: no RM amount outside known prices, at least one `send_text`, no empty acknowledgement (regex on `^(ok|okay|baik|sekejap|sambung)\W*$`), handover expected when the owner's expected answer says "Serah staf"; writes `eval-report.html` with one column per model side by side (question, expected, each model's reply, pass/fail) so the owner can compare quality, plus per-model cost for the run and the projected monthly cost at 150 chats/day. Reports token usage and estimated monthly cost per `MODEL_REPLY`.

- [ ] Step 1: Judge unit tests for each check on hand-written cases.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `test-set runner and owner report`.

### Task 12: Deploy and soft launch

**Files:** Create `railway.json`, `Dockerfile` (or Nixpacks config), `docs/runbook-bm.md`

- [ ] Step 1: Deploy to Railway with env from Phase 0; `GET /health` returns ok on the public URL.
- [ ] Step 2: Set the 360dialog webhook URL to `<public>/webhook`; send a test message from a staff phone; confirm it is stored and answered within ~15 s, and visible in the phone app.
- [ ] Step 3: Run `npm run eval` against the filled Soalan Ujian; owner reviews `eval-report.html`; fix material/prompt until zero invented prices and all expected handovers happen.
- [ ] Step 4: Owner picks two models from the eval report (suggested: A = `claude-sonnet-5-5`, B = `claude-haiku-5-5`); set `MODEL_REPLY`, `MODEL_REPLY_B`, `SPLIT_PERCENT_B=50`, `AI_HOURS=09:00-22:00`; owner tops up prepaid credit (~RM150) and sets a monthly spend limit in the Anthropic Console.
- [ ] Step 5: Run the split test 3–4 days; check `/admin/split` daily. After it, owner chooses the winner: set `MODEL_REPLY` to it, `SPLIT_PERCENT_B=0`; widen `AI_HOURS` to 24/7 when the owner says OK.
- [ ] Step 6: Write `docs/runbook-bm.md` (what to do if AI says something wrong: turn AI off for that customer, edit Buku Info, press Refresh). Commit `deploy config and runbook`.

### Task 13: Split test (variant assignment and comparison)

> Order note: implement `assignVariant` (Step 1–4 for it) before Task 3, which calls it; the report and admin page can wait until after Task 9.

**Files:** Create `src/split/split.ts`; Modify `src/admin/routes.ts`, `src/admin/views.ts`; Test `test/split/split.test.ts`

**Interfaces:**
- Produces: `assignVariant(phone: string, percentB: number): "A"|"B"` — deterministic: first 4 bytes of sha256(phone) mod 100 < percentB → "B"; `splitReport(from: Date, to: Date): Promise<{variant, model, customers, orders, ordersPct, handoverPct, hilangPct, aiCostRm}[]>` (orders counted when created, COD or transfer; cost from `ai_usage` × per-model price table in `src/split/prices.ts`, USD→RM rate from env `USD_MYR`, default 4.5). `GET /admin/split` shows both rows in BM ("Pelanggan", "Jadi order", "% jadi", "Diserah staf", "Hilang", "Kos AI") with a plain-words verdict line only when each variant has ≥ 30 customers; otherwise "Data belum cukup".
- Split stays off unless `SPLIT_PERCENT_B > 0` and `MODEL_REPLY_B` is set; customers created before the test keep variant A.

- [ ] Step 1: Tests: same phone always gets the same variant; `percentB=0` → all "A", `100` → all "B", `50` over 1,000 generated numbers gives 40–60% "B"; `splitReport` on fixtures returns the right order counts per variant and "Data belum cukup" below 30 customers.
- [ ] Step 2: Run → FAIL. Step 3: Implement. Step 4: Run → PASS.
- [ ] Step 5: Commit `split test between two AI models`.
