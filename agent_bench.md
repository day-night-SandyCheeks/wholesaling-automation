# Agent roster — 4 active agents, each with a different job

## Why 4 active agents

One agent is a single point of failure: if they go quiet, your deal flow
stops. Fifty agents is noise: you cannot keep fifty relationships warm, and
you would mix up who said what about which deal. **Four is the number** —
one per lane, each covering something the others do not:

| Lane | Agent | Why this lane needs its own agent |
|---|---|---|
| Riverside comps + deal flow | Peter Mckernan | Riverside-based, says wholesaling out loud |
| Off-market + buyer network | Tyler Hungerford | Runs a fix-and-flip company, finds on- and off-market |
| Temecula Valley + investor buyers | Tyson Robinson | Invests himself, covers Temecula / Murrieta |
| Riverside residential + backup comps | Beth Spradley | 24 Riverside reviews, second Riverside voice |

Three would leave a gap (no Temecula coverage, or no backup in Riverside).
Five or more would spread you thinner than your time allows — one real
check-in per agent per week is the most this schedule holds. Four agents,
one touch each per week, every week.

**Status key:** ACTIVE = working with them now. BACKUP = vetted, not active
yet. PAUSED = went quiet or you paused them — do not send them deals until
you re-engage (see agent_playbook.md). Fill in your current agent at the top
if you already have one — they become agent 5, and the roster stays 4 + you.

## Active roster

| # | Agent | Area | Good for | Status |
|---|---|---|---|---|
| 0 | _(your current agent — fill in)_ | | comps, deal access, paperwork | FILL IN |
| 1 | Peter Mckernan | Riverside, CA | Riverside comps, fix & flip deals, wholesaling | ACTIVE |
| 2 | Tyler Hungerford | Inland Empire / Riverside | Off-market deals, buyer network, fix-and-flip | ACTIVE |
| 3 | Tyson Robinson | Temecula Valley | Temecula / Murrieta, investor buyers | ACTIVE |
| 4 | Beth Spradley | Riverside, CA | Riverside residential, backup comps | ACTIVE |

Each agent has their own prompt file in `agent_prompts/` (their name, area,
strengths, current deals, conversation log, and copy-paste prompts) and their
own rows in `agents.csv` (the deal tracker). **Never put two agents' deals in
one message, one prompt, or one row.** The routing rules are in
`agent_prompts/ROUTING.md` — read it before you message any agent.

## The agents

### 1. Peter Mckernan — Riverside, CA (comps + Riverside deal flow)
- Works with investors "from flipping, wholesaling, rentals to house hacks."
- Focus: fix & flip, multi-family (2–4 units), single-family rental.
- Why active: Riverside-based and says wholesaling out loud — the closest
  fit to your buy box.
- Find him: BiggerPockets Riverside agents page —
  https://www.biggerpockets.com/ca/riverside/agents
- Prompt file: `agent_prompts/peter-mckernan.md`

### 2. Tyler Hungerford — Inland Empire / Riverside (off-market + buyers)
- Investing agent; runs a fix-and-flip company out of Riverside.
- Finds on- and off-market properties across Southern California, expertise
  in the Inland Empire. Lists Wholesaling among his strategies.
- Why active: off-market access and a buyer network — the two things the
  other three do not bring.
- Find him: https://www.biggerpockets.com/users/tylerh117
- Prompt file: `agent_prompts/tyler-hungerford.md`

### 3. Tyson Robinson — Temecula Valley (investor buyers)
- Top agent in the Temecula Valley for 10+ years; invests in real estate
  himself. Covers Temecula, Murrieta and surrounding areas.
- Why active: an agent who invests himself understands a wholesale deal, and
  he is your only Temecula Valley coverage.
- Find him: BiggerPockets East Hemet agents page —
  https://www.biggerpockets.com/ca/east-hemet/agents
- Prompt file: `agent_prompts/tyson-robinson.md`

### 4. Beth Spradley — Riverside (backup comps + second Riverside voice)
- 24 reviews in Riverside on HouseCashin's Riverside list.
- Why active: a second Riverside voice for comps, so one agent's comp
  opinion is never the only opinion on a deal.
- Find her: https://housecashin.com/directory/investor-friendly-realtors/riverside-ca/
- Prompt file: `agent_prompts/beth-spradley.md`

## Your current agent (fill in)

| | |
|---|---|
| Name | _(fill in — the agent you work with now)_ |
| Phone / email | |
| What they do for you | comps, deal access, purchase paperwork |
| Last deal together | |
| Prompt file | _(create `agent_prompts/<their-slug>.md` from the template in ROUTING.md)_ |

Nothing in this automation is locked to one agent. Your leads (leads.csv),
your buyers (buyers.csv), your screened deals (screened.csv) and your deal
math all live in YOUR repo, not in any agent's system. That is the whole
point of the roster: if one agent goes quiet, the other three keep the flow
going and you move the same files to the next one.

## How to vet an agent (before you lean on them)

Ask each one, in one short message (the exact prompts are in their
`agent_prompts/` file):
1. "What were the last three investment deals you closed in Riverside County,
   and how did they perform?" (An investor agent has the numbers ready.)
2. "How do you handle off-market deals and wholesale assignments — have you
   worked with a wholesaler before?"
3. "What do you need from me to send me deals — my buy box is [yours]?"

Keep the roster warm: one short check-in per agent per week — a screened
deal, a comp question, a thank-you. A cold roster is not a roster.

## How to switch (when an agent stops working with you)

1. **Finish or release first.** Never switch mid-contract. If a deal is live
   with the old agent, finish it with them or release it cleanly first.
2. **Tell the old agent plainly.** One short message: "Thanks for your help —
   I'm going to work with another agent for now." No ghosting, no blame.
3. **Mark them PAUSED in the roster and in `agents.csv`.** Their deals stay
   in the tracker with their name on them — do not reassign their rows to
   another agent.
4. **Hand the next agent the same files.** Your buy box (areas, price range,
   property type, close speed), one live screened deal, and the buyers list.
   That is the whole handover — nothing lives in the old agent's system.
5. **Update the roster table** so it always shows who is current.

## The agent's lane (so nobody oversteps)

- Your agent represents YOU: comps, deal access, purchase paperwork.
- The wholesale contract is YOURS as the buyer. You sign it, you disclose in
  writing that you may assign it, and you find the end buyer.
- Nobody markets the house itself as if they own it. You only ever sell your
  rights under the contract — that is the California buyer-assignor rule.
- One agent, one deal: a deal lives with exactly one agent in `agents.csv`.
  If two agents touch the same deal, pick one and note the other as "also
  saw it" — never let two agents work the same deal in parallel.
