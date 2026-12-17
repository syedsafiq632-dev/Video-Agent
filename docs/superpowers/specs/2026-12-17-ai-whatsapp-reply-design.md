# AI WhatsApp Reply — Design

Status: draft v2 (coexistence), waiting for owner approval. To move into its own repository before building (it does not belong in video-agent).

## Intent

The owner runs a small Malaysian online business that sells through Facebook/IG lead and Click-to-WhatsApp ads. 100–200 customer chats a day arrive on one WhatsApp number (+60 11-7115531). Today replies are manual and SleekFlow is too expensive. The owner wants an AI that:

- replies to every customer, for sales and customer service, in casual Malay like their team does;
- sends product images;
- follows a sales playbook ("blueprint conversation") the owner writes;
- gets better at selling over time **without making things up**;
- records customers and purchases in a database the owner can see;
- runs on the official WhatsApp API so the number is not at risk of a ban.

Success: most chats are handled end to end by the AI, orders land in the records without retyping, the owner can see who bought, and staff only touch chats the AI hands over.

## Goals

1. Auto-reply to every inbound WhatsApp message within seconds, 24/7.
2. Sales flow driven by the owner's playbook: greet, find need, recommend, handle objections, close, collect order details.
3. CS flow: look up the customer's orders and answer status questions; answer FAQs.
4. Send images from an owner-managed set, at moments the playbook defines.
5. Hand over to a human when the AI is unsure, the customer is angry, or asks for a person; the AI then stays silent in that chat until staff switch it back on.
6. Record customers, orders and all messages. Customer status: Lead → Dah Beli once an order is marked paid.
7. Supervised learning loop (see below).
8. Staff keep using the WhatsApp Business app on their phone for chats (coexistence). A small phone-friendly admin page handles orders, J&T export, AI on/off and weekly suggestions.

## Non-goals (v1)

- Broadcasts / promo blasts and follow-up messages outside WhatsApp's 24-hour reply window (these need paid template messages).
- Payment gateway (payment is bank transfer with receipt photo, or COD).
- Shopee / website integrations, and automatic J&T API booking (v1 exports a file staff upload to J&T instead).
- Voice notes (AI replies asking the customer to type, and flags the chat).
- Multiple WhatsApp numbers or multiple businesses.

## Anti-goals (a failure even if it "works")

- The AI states a price, promo, stock level, delivery date or policy that is not in the owner's material.
- The AI changes its own behaviour without the owner seeing and approving it.
- Spammy behaviour that drags down the number's quality rating.
- Staff lose sight of a chat (a handover nobody sees).
- The owner can't see or fix the AI's knowledge without a developer.

## Constraints

- **Keep the phone app (owner's requirement).** The owner rejected moving chats to a browser inbox. The number stays in the WhatsApp Business app and is connected to the Cloud API through **coexistence**. Meta only offers coexistence onboarding through a Solution Partner / Tech Provider, so we use a **low-cost BSP purely as the pipe** (candidate: 360dialog; reportedly from about €49/number/month, to be confirmed) that supports coexistence and forwards webhooks to our app, including `smb_message_echoes` (messages staff send from the phone). The number is disconnected from SleekFlow and re-onboarded via that BSP's coexistence signup. Click-to-WhatsApp ads keep working.
- Coexistence limits: the phone app must be opened at least every 13 days; no Official Business Account badge; 20 msg/s (irrelevant at this volume).
- Cost target: well under SleekFlow. Rough monthly: BSP fee (~RM250, to confirm), hosting RM20–50, AI RM100–250 at 100–200 chats/day, Meta free for customer-initiated replies within 24h.
- Owner is non-technical and works in Malay. Everything the owner edits must be a familiar tool (Google Docs, Google Drive, Google Sheets) or a simple screen in the inbox.
- Customer addresses and phone numbers are personal data (PDPA): inbox behind login, secrets only in host environment variables, nothing in the repo.

## Approaches considered

| | What | Trade-off |
|---|---|---|
| A1 | Own app on Meta Cloud API directly, chats in our browser inbox | Cheapest; but the phone app can't be used for the number — **owner rejected** |
| A2 (picked) | Own app (AI, database, admin page) behind a low-cost coexistence BSP | Phone app stays, staff work as today; adds a BSP fee; still far cheaper than SleekFlow and fully fitted |
| B | Cheaper SaaS with built-in AI | Fastest; still a monthly fee, limited playbook/learning control, locked in |
| C | Keep SleekFlow, plug our AI in via its API | Keeps their inbox; still pays SleekFlow, which is the owner's main complaint |

Owner chose A2: SleekFlow is too expensive, and staff must keep the WhatsApp phone app.

## Design

### Parts

1. **Webhook app** (one Node/TypeScript service) — receives WhatsApp messages from Meta, stores them, runs the AI, sends replies.
2. **Database** (Postgres) — source of truth: customers, conversations, messages, orders, images, playbook versions, examples, suggestions.
3. **Google Sheet mirror** — read-only live copy of Customers, Orders, Chats for the owner. (Builder's call on push-on-change vs. periodic sync.)
4. **Owner material**
   - *Buku Info* (Google Doc): products, prices, promos, shipping, payment details, FAQ.
   - *Playbook* (Google Doc): conversation stages, preferred phrases and tone, objection handling, forbidden actions, when to send which image.
   - *Gambar* (Google Drive folder): image files with clear names, each referenced from the playbook.
   Templates "AI WhatsApp – Bahan" (1. Buku Info, 2. Playbook Sales, 3. Soalan Ujian AI, Gambar/) live in the AGR HQ Drive (agrhypermarket@gmail.com), folder id `1jvoMGUhoYrW30YGwdSafTIGzBK_YNk80` (created 2026-12-17). An earlier copy in the owner's personal Drive is obsolete. Package codes P1–P4 in Buku Info are the keys the order code uses.
   The app pulls these on a short interval (and on a "Refresh" button) and keeps versioned copies.
5. **Admin page** (web, phone-friendly, login): order list with "Dah Bayar" and J&T export / tracking paste, per-customer AI on/off, handover list, weekly suggestions (Lulus / Tolak), "Refresh material" button. Chats themselves are read and answered in the WhatsApp phone app.
6. **Staff alerts**: on handover the app sends a WhatsApp message to the staff's personal numbers (e.g. "Chat Aina perlu dibalas: komplen barang pecah" + link to the chat). Builder to pick the cheapest reliable channel (a utility template from the business number, or a separate notifier).

### How a message is handled

1. BSP → webhook. Store message. If AI is off for this chat, stop (staff see it in the phone app).
   - A staff message from the phone (`smb_message_echoes`) is stored too and **pauses the AI for that chat** (default 12 hours since last staff message; admin page can resume earlier). This avoids the AI and staff talking over each other.
2. **Ad detection**: Click-to-WhatsApp messages carry a `referral` object (ad id, headline, body, source URL). The app maps ad → product/package (owner keeps a small "Iklan" table in Buku Info: ad keyword/headline → product code; unknown ads fall back to headline text). The first reply names that product/promo so the customer never re-explains, even when the first message is only the prefilled "nak tahu lebih lanjut".
3. Build context: Buku Info, Playbook, approved lessons, a few best example chats, this customer's history and orders.
4. AI replies through **tools**, not free text alone:
   - `send_text`, `send_image(image_name)` — image must exist in the image set.
   - `lookup_orders(phone)`.
   - `create_order(package, qty, name, phone, address, postcode, state, payment)` — payment is `transfer` or `cod`. Prices come from the package list in Buku Info, not from the AI's words; the app recomputes the total (and COD amount). Before calling it the AI must send an order summary and get the customer's "ya".
   - `handover(reason)`.
5. **Reply rules** (owner requirement: "solid", never "ok, sambung"): every reply first answers what the customer actually asked, then moves one Playbook step forward with one question; no empty acknowledgements; 2–3 short lines. Enforced in the prompt and checked in the test set.
6. Guardrails: answer only from the material; if a fact is missing → handover, never guess. Prices and totals are checked by code against Buku Info before sending. Rate-limit replies per chat; never message a customer first.
7. Transfer: customer sends a receipt image → AI thanks them, order flagged "Resit diterima" for staff to verify and mark paid. COD: order goes straight to "Sedia pos" once confirmed.
8. Shipping: staff tick orders in the inbox and download a J&T bulk-upload file (J&T's own column format; builder to get the current template), upload it to J&T, then paste tracking numbers back (bulk paste) so the AI can answer "bila sampai". Order status: Baru → Resit diterima → Dah Bayar / Sedia pos (COD) → Dah Pos → Selesai / Gagal COD.

### Learning loop (supervised)

- Each conversation is tagged by outcome: *jadi order*, *hilang* (no reply for N days after a price/offer), *diserah*.
- When staff take over and reply, those replies are saved as candidate examples.
- Weekly, a stronger AI model reviews the week's chats and writes a short Malay report with concrete suggestions (e.g. "show testimonial before price"), each with the chats that support it.
- Owner taps **Lulus / Tolak** per suggestion in the inbox. Approved ones become "lessons" added to the AI's context; owner can also promote good chats to "contoh terbaik". Every change is versioned and can be undone.
- Nothing changes the AI's behaviour without that approval.

### Model choice and split test (owner requirement)

AI cost depends on the Claude model (rough monthly at 150 chats/day: top tier RM2,500–3,500, mid RM1,200–1,700, cheapest RM100–200). Before paying for a month the owner wants a trial: (1) all models answer the same test questions side by side; (2) a 3–4 day split test with half of new customers on each of two chosen models, office hours only, comparing orders, handovers and AI cost per group; (3) the owner picks the winner. Anthropic runs on prepaid credit with a spend limit, so the trial cost is capped.

### Before go-live

- A test set of ~30 real-style customer questions (sales, CS, tricky, off-topic) run against the AI; owner reviews answers. Must pass with no invented facts.
- Soft launch: AI on for a share of new chats or office hours first, then all.

## Decided by the owner

- Approach A (own system on Cloud API), dropping SleekFlow.
- Records go to a sheet automatically from the start; no existing sales records to import.
- Volume 100–200 chats/day.
- AI must send images, follow the owner's playbook, and improve sales over time without making things up.
- Owner approves learning (accepted in conversation).
- Payment: bank transfer and COD. Orders are shipped with J&T, submitted by staff.
- Products: 3–4 packages.
- Staff: 1–2 people, both see all chats (no sales/CS split), in the WhatsApp phone app.
- Coexistence via a low-cost BSP; keep the phone app. BSP budget ~RM250/month accepted.
- **Accounts:** everything for this project (Google Drive material, BSP, hosting, AI provider, admin logins) is under the business Google account agrhypermarket@gmail.com (Drive connector "AGR HQ"), not the owner's personal account. The owner does every sign-up/login themselves; the builder only lists what is needed.
- Owner reviews a draft at each stage before building proceeds (flow draft v2 shown 2026-12-17). Customer counts as "Dah Beli" when a transfer is marked paid or a COD parcel is delivered (Selesai).

## Left to the builder

- Hosting provider, exact Claude models per task (cheap tier for replies, stronger for weekly review), Sheet sync mechanism, inbox UI framework, how Google material is fetched (service account).
- Exact handover detection heuristics beyond the three rules.
- "Hilang" threshold N (suggest 3 days).
