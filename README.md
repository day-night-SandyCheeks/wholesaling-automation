# Wholesaling real estate — automation for Jessica (Riverside / Grand Terrace, CA)

Built Dec 5, 2026 from the reel she sent: Olivia Schremmer (@olivia_schremmer),
"The Wholesale Girl" — "$8,000 assignment fee on a random Thursday. No
renovations, no tenants, no property ownership."

## The reel, checked

What she shows is real, and the $8,000 fee is a normal size. What the reel
does not show is the work before that Thursday.

- She found a distressed house listed on Zillow for $105,000, put it under
  contract, and assigned the contract to an investor for an $8,000 fee. She
  shows a closing statement with the $8,000 fee and an incoming wire for
  $44,126.91. That $44k wire is NOT her profit — it is most likely the full
  closing wire (purchase price plus fee). Her profit is the $8,000 fee.
- She ends the video asking viewers to comment "INFO" — she is selling
  coaching. That does not make the deal fake, but it is why the hard parts
  (finding the seller, getting the contract, finding the buyer) are not in
  the video.

**The second reel's method** (https://www.instagram.com/reel/DfI7MHyi0A5/,
"The best business in the world", same creator): find pre-foreclosure
properties on **Auction.com**, verify the equity on **Assigns.com**,
contract them, and resell the deal on **Facebook** for a markup. All four
steps are online — that is virtual wholesaling, no property visits needed.
Two changes for her: **she will not use Facebook** (she knows herself — she
gets lazy and inconsistent there), so disposition goes to the cash buyers
in `buyers.csv` by email/text instead, and the automation now drafts those
buyer messages (`outreach_drafter.py --side buyer`). The Auction.com source
is in `lead_finder.py` — it is blocked by bot protection (see below), so
Auction.com stays a manual check. Assigns.com is a manual equity check on
every Auction.com lead, before the screener.

**The third reel's method** (https://www.instagram.com/reel/Dggo8yRisqk/,
same creator, Dec 3, 2026 — "Hot take: working a job you hate for shit
money isn't your only option"): find distressed homes on **Auction.com**,
check the equity on **Propwire.com**, contact the owner through **Cyber
Background Checks**, and assign the contract through **MaxDispo.com**.
The first two steps are already in this build — Auction.com is in
`lead_finder.py` (blocked, manual) and the equity check now has a Propwire
step (free account, see setup.md Tap 6 / the Auction.com manual path).
The owner-contact step is new (setup.md Tap 6B) — use Propwire's $0.10
trace first, not Cyber Background Checks' ~$30 report. And the MaxDispo
step is deliberately NOT in this build: MaxDispo takes 50% of your
assignment fee (see "MaxDispo" below), so disposition stays with the
52-buyer list in `buyers.csv` and the buyer drafts.

## How much will I make, and when, and how fast? (her question, answered plain)

**Per closed deal:** a typical assignment fee is **$5,000–$20,000**. The
biggest survey of working wholesalers (Real Estate Bees, 1,000+ wholesalers)
puts the national average at **about $13,000** per closed deal. Entry-level
deals often land at $2,500–$5,000. After marketing costs and closing fees,
the net is usually 60–75% of the gross fee. So the reel's $8,000 is real and
ordinary — not small, not huge.

**How often leads close:** most leads never close. The industry benchmark is
roughly **10–15 written offers to close one deal**, and **20–30% of signed
contracts fall through** before closing. Most leads never even become a
contract. Expect to talk to a lot of sellers for every deal that pays.

**How long to the first deal:** with consistent outreach, beginners typically
close **1–2 deals in their first few months**. A realistic first-deal timeline
is **60–120 days** of steady work — finding sellers, making offers, getting
one under contract, finding a cash buyer, closing. Not days. Not one Thursday.

**Is there a daily amount? No.** There is no reliable daily income from
wholesaling. You get paid per closed deal, and deals are lumpy — nothing for
weeks, then one fee. Anyone promising a fixed amount per day is selling
something.

**Against her filter (free / no Claude Code / fast money / automated):**
free — yes, this is $0. No Claude Code — yes. Fast money — **no**: first
money realistically in 2–4 months, per closed deal only. Automated without
her help — **only partly**: finding, screening, and drafting are automated;
negotiating, signing a contract, and closing are hers and cannot be automated.
This is the slowest of her money lanes to first pay, and the README says so
rather than hiding it.

## The $5,000/month math — what it actually takes (her new question)

She wants $5,000 a month on a consistent basis. Here is the honest math,
using only the benchmarks above. **Nothing here is a promise of $5,000 a
month.** It is the volume that an average of $5,000 a month requires.

**The target, stated right:** $5,000 a month NET, on average, is $60,000 a
year net. NET matters — after marketing and closing costs, a deal keeps
60–75% of its gross fee.

**How many closed deals a year?**
- At the average fee (~$13,000 gross → ~$7,800–$9,750 net, call it ~$8,750):
  $60,000 ÷ $8,750 ≈ **7 deals a year** — about 1 deal every 7–8 weeks.
- At the low end ($5,000 gross → ~$3,000–$3,750 net, call it ~$3,375):
  $60,000 ÷ $3,375 ≈ **18 deals a year** — about 1.5 deals a month.
- So: **7 average deals a year, or 18 small ones.** The fee size decides
  everything. One $13,000 deal is worth almost four $5,000 deals.

**How many offers does that need?**
- At 10–15 written offers per closed deal: 7 deals need **70–105 offers a
  year — 6–9 offers a month, about 2 a week**. 18 deals need **180–270
  offers a year — 15–22 a month, 4–5 a week**.
- And 20–30% of signed contracts fall through, so 7 closes need about
  **9–10 signed contracts a year**; 18 closes need about **24**.

**How many leads does that need?**
- This part is an ASSUMPTION, not a benchmark: if roughly 1 in 10 leads
  becomes a written offer, then 6–9 offers a month need **60–90 leads a
  month — 15–22 a week**. The low-end path needs **150–220 leads a month —
  35–55 a week**. If your lead-to-offer rate is worse than 1 in 10, the
  lead number goes up. Track your real rate in leads.csv and screened.csv
  and use that instead of this guess.

**What "consistent" really means in wholesaling:**
- $5,000 a month is an AVERAGE, not a paycheck. Income is lumpy by nature.
  A year with 7 average deals is ~$61,000 net even if five months are $0
  and one month is $26,000 (two deals closing together). Months with $0
  will happen — the average is what counts, and the average is only real
  after a full year of closed deals.
- Consistency is the PIPELINE, not the paycheck: leads in every week,
  offers out every week, one touch per agent per week. If the pipeline
  stops for a month, the closings stop two months later.
- Four agents widen the funnel — more lanes, more chances at leads, comps,
  and buyers — but they do not multiply closings. The bottleneck is still
  signed contracts that survive to closing, and cash buyers who actually
  close. More agents help you find deals; they cannot make a deal close.

**The weekly rhythm that sustains it (average-fee path):**
- ~15–20 new leads a week, ~2 written offers a week.
- 1 touch per agent per week (4 agents = 4 touches).
- 1 buyer check-in a week.
- Log every deal in `agents.csv` and every lead in `leads.csv` the same day
  it happens — a pipeline you cannot see is a pipeline you cannot keep full.

**Honest timeline:** first money realistically 2–4 months in. A $5,000-a-
month average is a year-one stretch goal, not a month-one result. It is
reachable at 7 average deals a year — but only if the weekly rhythm above
actually happens every week.

## California law, in plain words

- **Legal today as a buyer-assignor.** You sign a purchase contract as the
  buyer — that gives you "equitable interest" in the house. Then you sell
  your rights under that contract to an end buyer for an assignment fee. You
  sell the CONTRACT, not the house. You never own the house.
- **The contract must have an assignment clause** saying you can assign it.
  Without that clause, you may not be able to transfer it.
- **Do not act as a broker for someone else.** Negotiating a purchase or sale
  for another person, for compensation, needs a real estate license. You are
  the principal in your own deal — that is the line.
- **The fee is an assignment fee, not a commission.** A payment structured as
  a commission contingent on the sale closing can look like an illegal
  brokerage commission.
- **Tell the seller, in writing, that you may assign the contract** and that
  you do not intend to take title yourself. Hiding it is how deals die at
  closing.
- **Watch AB 1850.** A California bill (AB 1850, Irwin, introduced Feb 2026)
  would make wholesaling a licensed broker activity and require a license
  plus written disclosure. It is a BILL, not law yet (in committee April
  2026) — but if it passes, this whole lane changes. Check its status before
  your first deal.
- **Correction:** an earlier note named SB 1323 as the wholesaling rule. That
  is wrong — SB 1323 (2022) was about foreclosure equity sales, not
  wholesaling. The rule above is the current one.

This is not legal advice. Before your first contract, have a real estate
attorney or a title company look at your purchase agreement and assignment
form. One review is cheaper than one dead deal.

## What this automation does

| Piece | File | What it does |
|---|---|---|
| Lead finder | `lead_finder.py` | Pulls free public Craigslist Inland Empire RSS, tries the public Auction.com pre-foreclosure search pages (usually blocked by bot protection — logged, never faked), keeps FSBO/distressed listings in her area, writes `leads.csv` + `leads.md`, deduped. |
| Deal screener | `deal_screener.py` | The 70% rule: max offer = 70% of ARV − repairs − your fee. Verdict PASS / CONSIDER / SKIP. Single deal or `--batch` a CSV. |
| Outreach drafter | `outreach_drafter.py` | Writes the first text/voicemail to a seller, with the honest assignment disclosure built in. `--side buyer` drafts the first message to a cash buyer from `buyers.csv` about a passed deal (address, asking price, ARV only if already known). Drafts only — it sends nothing. |
| Reply handler | `reply_handler.py` + `reply_playbook.md` | Drafts the reply to whatever a seller or buyer writes back — interested, "what's your offer?", too low, "is this a scam?", photos, close fast, proof of funds, wrong number, off-topic. One draft, one case, never a price, never a closing date, never sent. |
| Daily run | `.github/workflows/daily.yml` | GitHub Actions, free tier, runs the finder every morning and commits new leads. |
| Buyers list | `buyers.md` + `buyers.csv` template | Free places to find cash buyers in the Inland Empire, and what to ask each one. |
| Agent roster | `agent_bench.md` | 4 ACTIVE agents, one per lane — Peter, Tyler, Tyson, Beth. Why 4, how to vet, how to switch. |
| Agent playbook | `agent_playbook.md` | Honest tactics to keep her current agent engaged — value first, reciprocity, real social proof, specific asks, a real BATNA. Tactics that need deception are listed as left out, with why. |
| Agent prompt pack | `agent_prompts/ROUTING.md` + one file per agent | Master routing rules + 6 copy-paste prompts per agent (vetting, comps, deal handover, weekly check-in, buyer intro, re-engagement). Every prompt names its agent. Rules so agents never get confused together. |
| Agent deal tracker | `agents.csv` | One row per deal: agent, deal, stage, last contact, next step. One agent per deal, always. |
| Manual leads | `manual_leads_template.csv` | For leads found by hand (Zillow FSBO — Zillow blocks bots, so it is not automated). Fill it in, run the screener with `--batch`. |

## What it CANNOT do (say this plainly)

- It cannot negotiate, sign a purchase contract, assign a contract, or close
  a deal. Those are hers. No automation closes a wholesale deal by itself.
- It cannot find a cash buyer for her. Buyers are people; buyers.md tells
  her where to meet them, but she has to meet them. It CAN draft the first
  message to a buyer once she has one (`--side buyer`) — the buyer still
  has to be a real person she knows.
- It cannot make sellers say yes, and it cannot make a lead close.
- **First run, Dec 5: 0 leads.** Craigslist returned HTTP 403 from this
  machine (it blocks datacenter IPs). The script handled it cleanly and
  logged it in leads.md. It may work from GitHub Actions or her laptop —
  the daily run will keep trying. Until then, Zillow FSBO by hand plus the
  manual template is the lead path, not a failure of the idea.
- **Auction.com, verified Dec 5: blocked too.** Auction.com answers
  automated requests with an Incapsula bot-block page (HTTP 200, empty
  body). `lead_finder.py` tries the search pages, logs the block clearly,
  and carries on — it never fakes a listing. Auction.com is a manual check
  in a browser; log what you find in `manual_leads_template.csv` and check
  the equity on Propwire.com (free account) or Assigns.com before
  screening — never call on a lead whose equity you have not verified.

## MaxDispo — the paid way to sell a deal (not used here)

MaxDispo.com (run by Max Dier, promoted by Olivia) will sell your
contracted deal for you: they comp it, market it to their buyers,
negotiate, and run title to close. It costs $0 up front — there is no
monthly fee and no retainer. The catch is the split: **they take 50% of
your assignment fee at closing**. On an $8,000 fee, that is $4,000 to
MaxDispo and $4,000 to you. If the deal does not close, nobody pays
anything. (An earlier comment said $89 a month — that is wrong;
MaxDispo's own site states the fee is the 50/50 split, verified Dec 6,
2026.)

The free replacement in this build is the 52 verified cash buyers in
`buyers.csv` plus the buyer drafts (`outreach_drafter.py --side buyer`).
You keep 100% of the fee — but you do the buyer outreach, the
negotiation, and the title coordination yourself.

## How to run it

```bash
python3 lead_finder.py          # find leads (needs only `requests`)
python3 deal_screener.py --price 105000 --arv 250000 --sqft 1200 --repair-level medium
python3 outreach_drafter.py --name "Ms. Johnson" --address "123 Main St, Riverside" --price 105000 --agent peter-mckernan
python3 deal_screener.py --batch manual_leads_template.csv
python3 reply_handler.py --side seller --address "123 Main St, Riverside" --price 105000 --agent peter-mckernan --message "That price is way too low"
python3 reply_handler.py --side buyer --address "123 Main St, Riverside" --price 105000 --agent tyler-hungerford --message "Can you close in 7 days?"
python3 outreach_drafter.py --side buyer --name "Marcus" --address "123 Main St, Riverside" --price 105000 --arv 250000 --agent tyler-hungerford
```

Buyer drafts (`--side buyer`): the first message to a cash buyer from
`buyers.csv` about a deal that passed the screener — address, asking price,
ARV only if you pass `--arv` (a number you already know, never guessed).
The draft says you are lining the deal up and will send the numbers once
the contract is in hand; it never claims the property is already under
contract. **Send a buyer draft only once the property IS under contract**
— do not share a seller's address with a buyer before then (buyers.md).
Same agent stamp as the seller side: unknown slug refused, no `--agent` =
UNASSIGNED. `reply_playbook.md` has buyer-draft examples.

Reply handler: paste the message you received with `--message`, say
`--side seller` or `--side buyer`, and give the deal (`--address`,
`--price`, `--arv` only if already known). It prints one draft for the
case it matched — or a fallback that acknowledges what they said and asks
one clarifying question. It never states a dollar offer, a fee, or a
closing date, and there is deliberately no `--offer` flag. Same agent
stamp as the drafter: unknown slug refused, no `--agent` = UNASSIGNED.
`reply_playbook.md` is the one-page case list with example exchanges.

The `--agent` flag on the drafter stamps the draft with the agent it belongs
to. An unknown agent slug is refused (exit code 2) instead of drafting.
With no `--agent`, the draft is stamped UNASSIGNED and must not go out until
an agent is picked.

## Files in this folder

README.md, setup.md, lead_finder.py, deal_screener.py, outreach_drafter.py,
reply_handler.py, reply_playbook.md,
requirements.txt, .github/workflows/daily.yml, buyers.md, buyers.csv,
agent_bench.md, agent_playbook.md, agent_prompts/ROUTING.md,
agent_prompts/peter-mckernan.md, agent_prompts/tyler-hungerford.md,
agent_prompts/tyson-robinson.md, agent_prompts/beth-spradley.md, agents.csv,
manual_leads_template.csv, leads.csv, leads.md, seen.json, screened.csv.

## Sources

- Reel: https://www.instagram.com/reel/DglP_8rCMEu/ (Olivia Schremmer, Dec 5, 2026)
- Second reel (the Auction.com method): https://www.instagram.com/reel/DfI7MHyi0A5/ (Olivia Schremmer, "The best business in the world", Oct 30, 2026) — pre-foreclosures on Auction.com, equity on Assigns.com, contract, resell on Facebook. Facebook step replaced by buyers.csv for her.
- Third reel (the Propwire / Cyber Background Checks / MaxDispo method): https://www.instagram.com/reel/Dggo8yRisqk/ (Olivia Schremmer, Dec 3, 2026) — distressed homes on Auction.com, equity on Propwire.com, owner contact via Cyber Background Checks, assign through MaxDispo.com.
- Propwire: free core ($0, no credit card — search, 21 lead types, owner/mortgage/equity data, comps); Gold $119/mo (one review says $97/mo — unconfirmed); skip trace $0.10 per successful trace, free account ~10 trace credits/mo (REsimpli review Oct 29, 2026; Goliath Data comparison Nov 2026). Equity (mortgage balance + estimated value) is in the free property record.
- Cyber Background Checks: people-search site (cyberbackgroundchecks.com); no price published on its homepage (checked Dec 6, 2026). One competitor page claims $29.95/report or $49.95/month — unverified, from a competitor. The build's cheap path is Propwire Deep Trace at $0.10 per successful trace.
- MaxDispo: maxdispo.com — no monthly fee, no retainer; the fee is a 50/50 split of the assignment fee at closing (verified on its own site, Dec 6, 2026).
- Fees: Real Estate Bees survey via RealEstateSkills + WholesaleRealEstateInvesting (2026) — typical $5,000–$20,000, average ~$13,000; ~10–15 offers per close; ~20–30% of contracts fall through; beginners 1–2 deals in the first few months.
- California law: LegalClarity "Is Wholesaling Legal in California?"; California Legislature AB 1850 (2025–26) — leginfo.legislature.ca.gov.
- Agents: BiggerPockets Riverside agents (biggerpockets.com/ca/riverside/agents), Tyler Hungerford profile, HouseCashin Riverside directory.
