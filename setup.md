# Setup — wholesaling automation (her exact taps)

Everything here is $0. No paid sign-up, no card, no Claude Code. The repo is
NOT created yet — that is tap 1 below.

## Tap 1 — Create the repo (5 minutes, on GitHub)

1. Go to https://github.com/new (sign in as day-night-SandyCheeks).
2. Repository name: `wholesaling-automation`. Public.
3. Click **Create repository**. Do not add a README or .gitignore (the files
   below already include them).

## Tap 2 — Upload these files (5 minutes)

Upload everything in this folder to the repo (drag and drop on the GitHub
upload page, or use the GitHub desktop app):
`lead_finder.py`, `deal_screener.py`, `outreach_drafter.py`,
`reply_handler.py`, `reply_playbook.md`,
`requirements.txt`, `buyers.md`, `buyers.csv`, `agent_bench.md`,
`agent_playbook.md`, `agents.csv`, `manual_leads_template.csv`, `README.md`,
the `agent_prompts/` folder (ROUTING.md + one file per agent), and the
`.github/workflows/daily.yml` file (it must stay in the `.github/workflows/`
folder or Actions will not see it).

## Tap 3 — Turn on the daily run (1 minute)

1. In the repo, click the **Actions** tab.
2. Click **daily-leads** in the left list, then **Run workflow** → **Run
   workflow**. Check it finishes green and that `leads.csv` updates.
3. From then on it runs every morning at 6:00 AM Pacific by itself. No taps.

## Tap 4 — Run it on your laptop instead (or as well)

If you would rather run it on your laptop than GitHub:

```cmd
cd C:\Users\Vague\wholesaling-automation
pip install -r requirements.txt
python lead_finder.py
```

## Tap 5 — Fill in your agent + start the roster (5 minutes)

1. Open `agent_bench.md` and fill in your current agent's name, phone, and
   email at the top. If you do not have a current agent, leave it blank —
   the 4 active agents on the roster are the working set.
2. Send ONE agent a short vetting message — use the prompts in their
   `agent_prompts/<slug>.md` file (prompt 1). Peter Mckernan is first.
   That is how the roster stops being a list and starts being real.
3. Read `agent_prompts/ROUTING.md` once. It is the short list of rules that
   keeps the four agents from ever getting confused together. The one rule
   that matters most: every message names ONE agent, by full name, in the
   first line.

## Tap 6 — First lead, first screen (when a lead appears)

1. Look up the ARV from sold comps (Zillow/Redfin, free — a Zestimate alone
   is not an ARV).
2. Run: `python3 deal_screener.py --price <asking> --arv <ARV> --sqft <sqft>
   --repair-level <light|medium|heavy|full>`
3. Only call the seller if it says PASS or CONSIDER.
4. Draft the message: `python3 outreach_drafter.py --name <seller> --address
   <address> --price <asking> --agent <slug>` — the `--agent` stamps the
   draft with the agent it belongs to (peter-mckernan, tyler-hungerford,
   tyson-robinson, or beth-spradley). Read it, fix it in your own words,
   send it yourself. The script sends nothing.
5. Log the deal in `agents.csv` under the agent working it — one row, one
   agent, stage + next step. Update the row every time the deal moves.

## Tap 6B — Find the owner's number before you call (skip tracing)

A lead that passes the screener is useless until you can reach the owner.
That is the reel's third step — Cyber Background Checks — but do not pay
for it first. In order:

1. **Propwire first (cheapest).** The property record you already opened
   for the equity check lists the owner. Propwire's Deep Trace is **$0.10
   per successful trace** (you only pay when it finds a number), and the
   free account includes about 10 trace credits a month. One trace per
   owner is usually enough.
2. **Free people search next.** If Propwire has no number, try a free
   people search (TruePeopleSearch and similar) with the owner's name +
   city. The data can be stale — if the number is dead, move on; do not
   pay to chase one lead.
3. **Cyber Background Checks last, only if you must.** It is a
   people-search site (name / address / phone / email lookup). It
   publishes NO price on its homepage (checked Dec 6, 2026) — one
   competitor page claims **$29.95 per report or $49.95 a month**, but
   that is unverified, from a competitor. Do not buy a report until you
   have seen the price on its checkout page yourself. $30 for one phone
   number is a bad deal when Propwire traces at $0.10.
4. **Log what you find.** Write the owner's name + phone in your notes
   for the deal (the agents.csv row, or a note next to the lead).
   leads.csv keeps its columns — do not add new ones for phone numbers;
   the number belongs with the deal notes, not the lead list.
5. **Only use the number to contact the owner about their property.**
   These people-search sites are not consumer-reporting agencies and
   their data can be out of date. If the person says you have the wrong
   number, apologise and stop — reply_handler.py has that case.

## What to do when a feed is blocked

The first run found 0 leads because Craigslist returned 403 from the machine
it ran on (it blocks datacenter IPs). That is a feed problem, not a "no deals"
answer. The daily GitHub run tries again from a different machine each
morning. Until a feed works, the lead path is: Zillow FSBO by hand (search
"for sale by owner" + Riverside on Zillow — Zillow blocks bots, so this stays
manual) and driving for dollars (note distressed houses, log them in
`manual_leads_template.csv`, screen with `--batch`).

**Auction.com is blocked too — and it stays blocked.** Auction.com answers
automated requests with an Incapsula bot-block page (verified Dec 5, 2026:
HTTP 200, empty body). `lead_finder.py` tries the pre-foreclosure search
pages every run, logs the block in `leads.md`, and carries on — it never
fakes a listing. Do not try to work around the block (no paid proxy, no
scraper tricks). The Auction.com path is manual:

1. In your browser, go to auction.com → pre-foreclosures → Riverside /
   Riverside County. No login needed to browse.
2. For each property that looks like a deal, check the equity — that is
   the reel's second step, and it is manual too. Use **Propwire.com**
   (free account, no credit card — sign up at propwire.com, search the
   address, open the property record) and read two numbers: the
   estimated current value and the mortgage balance. Equity = value −
   mortgage balance. You need the equity BEFORE you call anyone: if the
   owner owes more than the house is worth (no equity), skip it; if the
   mortgage balance is above your max offer from the screener, the seller
   would have to bring cash to closing — most will not, so skip it too.
   **Assigns.com** (free lookup) is the backup if Propwire has no record
   for the address. Either way, never guess an equity figure — if neither
   site has the mortgage balance, do not call until you have it from the
   county records or the seller.
3. Log the ones with equity in `manual_leads_template.csv` (title, price,
   ARV, sqft, repairs, link), then screen them with
   `python3 deal_screener.py --batch manual_leads_template.csv`.
4. Only call the seller if it says PASS or CONSIDER — same as any other lead.

## Tap 8 — Draft a message to a cash buyer (no Facebook)

She does not post deals on Facebook — disposition goes to the cash buyers
in `buyers.csv` by email/text. When a deal passes the screener:

1. Pick the buyer from `buyers.csv` (52 verified cash buyers, Dec 6,
   2026 — keep adding as you meet more; buyers.md says where to find
   them for free).
2. Draft the message:
   `python3 outreach_drafter.py --side buyer --name "<buyer>" --address
   "<address>" --price <asking> --agent <slug>` — add `--arv <ARV>` only
   if you already know the ARV. Never guess one; without `--arv` the draft
   says nothing about ARV.
3. Read it, fix it in your own words, then send it yourself by email/text.
   The script sends nothing.
4. **Send it only once the property is under contract.** The draft names
   the seller's address, and that address must not reach a buyer before
   then (buyers.md). The draft itself never claims the property is already
   under contract — it says you are lining the deal up and will send the
   numbers once the contract is in hand.
5. Same agent stamp as every other draft: `--agent` is one of
   peter-mckernan, tyler-hungerford, tyson-robinson, beth-spradley. Unknown
   slug = refused. No `--agent` = UNASSIGNED, do not send until an agent is
   picked.
6. When the buyer replies, use `reply_handler.py --side buyer` (Tap 7) —
   it drafts the reply to whatever they say back.

## MaxDispo — why it is not in this build

MaxDispo.com will sell a contracted deal for you (comps, marketing,
buyer calls, title to close) for $0 up front — but it takes **50% of
your assignment fee at closing**. On an $8,000 fee that is $4,000 gone.
The free replacement is Tap 8: the 52 verified cash buyers in
`buyers.csv` plus the buyer drafts. You keep the whole fee and do the
buyer work yourself. Do not send a deal to MaxDispo unless you have
decided the 50% is worth not doing the buyer work.

## What NOT to do

- Do not pay for PropStream, BatchLeads, or any lead list. This automation is
  built to stay $0.
- Do not pay $29.95 for one owner's phone number from Cyber Background
  Checks when Propwire traces at $0.10 per successful trace (Tap 6B).
- Do not sign a purchase contract without an assignment clause, and do not
  hide the assignment from the seller.
- Do not switch agents mid-deal. Finish or release the deal first
  (agent_bench.md).
- Do not mix agents: one message, one agent, one deal per row in agents.csv.
  If a draft has no agent stamp or the wrong one, do not send it.
- Do not count a lead as money. Money only exists when a deal closes.

## Tap 7 — When a seller or buyer replies (reply_handler.py)

1. Paste their message into the handler with the deal it belongs to:
   `python3 reply_handler.py --side seller --address "<address>" --price
   <asking> --agent <slug> --message "<what they said>"` — use `--side
   buyer` for a buyer. `--arv` only if you already know it; never guess one.
2. Read the draft it prints. It tells you which case it matched (interested,
   "what's your offer?", too low, "is this a scam?", photos, close fast,
   proof of funds, wrong number, off-topic). If it matched nothing, the
   fallback draft acknowledges what they said and asks one clarifying
   question — it never guesses what they meant.
3. Fix the draft in your own words, then send it yourself. The script sends
   nothing. It never puts a dollar offer, a fee, or a closing date in a
   draft — if a reply needs a number, you write the number.
4. `reply_playbook.md` is the one-page list of every case, what each draft
   should do, what it must never do, and example exchanges for both sides.
   Read it once before your first real reply.
