# AI WhatsApp Reply — Design

Status: draft, waiting for owner approval. To move into its own repository before building (it does not belong in video-agent).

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
8. Simple staff inbox, usable on a phone.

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

- **One number, one platform.** The number is currently on SleekFlow (coexistence). It must be disconnected from SleekFlow and registered on the owner's own Meta WhatsApp Cloud API app. The WhatsApp Business phone app will stop being used for this number; staff use our inbox instead. Click-to-WhatsApp ads keep working. Builder to verify whether coexistence can be kept for a self-built app; default assumption is no.
- Cost target: well under SleekFlow. Rough monthly: hosting RM20–50, AI RM100–250 at 100–200 chats/day, Meta free for customer-initiated replies within 24h.
- Owner is non-technical and works in Malay. Everything the owner edits must be a familiar tool (Google Docs, Google Drive, Google Sheets) or a simple screen in the inbox.
- Customer addresses and phone numbers are personal data (PDPA): inbox behind login, secrets only in host environment variables, nothing in the repo.

## Approaches considered

| | What | Trade-off |
|---|---|---|
| A (picked) | Own app on Meta Cloud API + Claude + own database, Google tools for owner editing | Lowest monthly cost, fully fitted to the owner, data owned; needs setup and someone to host it |
| B | Cheaper SaaS with built-in AI | Fastest; still a monthly fee, limited playbook/learning control, locked in |
| C | Keep SleekFlow, plug our AI in via its API | Keeps their inbox; still pays SleekFlow, which is the owner's main complaint |

Owner chose A because SleekFlow is too expensive.

## Design

### Parts

1. **Webhook app** (one Node/TypeScript service) — receives WhatsApp messages from Meta, stores them, runs the AI, sends replies.
2. **Database** (Postgres) — source of truth: customers, conversations, messages, orders, images, playbook versions, examples, suggestions.
3. **Google Sheet mirror** — read-only live copy of Customers, Orders, Chats for the owner. (Builder's call on push-on-change vs. periodic sync.)
4. **Owner material**
   - *Buku Info* (Google Doc): products, prices, promos, shipping, payment details, FAQ.
   - *Playbook* (Google Doc): conversation stages, preferred phrases and tone, objection handling, forbidden actions, when to send which image.
   - *Gambar* (Google Drive folder): image files with clear names, each referenced from the playbook.
   The app pulls these on a short interval (and on a "Refresh" button) and keeps versioned copies.
5. **Staff inbox** (web, phone-friendly, login): chat list with handover chats on top in red, reply box (text + image), per-chat AI on/off, order list with "Mark paid", weekly suggestions screen.

### How a message is handled

1. Meta → webhook. Store message. If AI is off for this chat, stop (staff will see it).
2. Build context: Buku Info, Playbook, approved lessons, a few best example chats, this customer's history and orders.
3. AI replies through **tools**, not free text alone:
   - `send_text`, `send_image(image_name)` — image must exist in the image set.
   - `lookup_orders(phone)`.
   - `create_order(package, qty, name, phone, address, postcode, state, payment)` — payment is `transfer` or `cod`. Prices come from the package list in Buku Info, not from the AI's words; the app recomputes the total (and COD amount). Before calling it the AI must send an order summary and get the customer's "ya".
   - `handover(reason)`.
4. Guardrails: answer only from the material; if a fact is missing → handover, never guess. Prices and totals are checked by code against Buku Info before sending. Rate-limit replies per chat; never message a customer first.
5. Transfer: customer sends a receipt image → AI thanks them, order flagged "Resit diterima" for staff to verify and mark paid. COD: order goes straight to "Sedia pos" once confirmed.
6. Shipping: staff tick orders in the inbox and download a J&T bulk-upload file (J&T's own column format; builder to get the current template), upload it to J&T, then paste tracking numbers back (bulk paste) so the AI can answer "bila sampai". Order status: Baru → Resit diterima → Dah Bayar / Sedia pos (COD) → Dah Pos → Selesai / Gagal COD.

### Learning loop (supervised)

- Each conversation is tagged by outcome: *jadi order*, *hilang* (no reply for N days after a price/offer), *diserah*.
- When staff take over and reply, those replies are saved as candidate examples.
- Weekly, a stronger AI model reviews the week's chats and writes a short Malay report with concrete suggestions (e.g. "show testimonial before price"), each with the chats that support it.
- Owner taps **Lulus / Tolak** per suggestion in the inbox. Approved ones become "lessons" added to the AI's context; owner can also promote good chats to "contoh terbaik". Every change is versioned and can be undone.
- Nothing changes the AI's behaviour without that approval.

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
- Staff: 1–2 people, both see all chats (no sales/CS split). Customer counts as "Dah Beli" when a transfer is marked paid or a COD parcel is delivered (Selesai).

## Left to the builder

- Hosting provider, exact Claude models per task (cheap tier for replies, stronger for weekly review), Sheet sync mechanism, inbox UI framework, how Google material is fetched (service account).
- Exact handover detection heuristics beyond the three rules.
- "Hilang" threshold N (suggest 3 days).
