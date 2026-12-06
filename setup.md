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

## What to do when a feed is blocked

The first run found 0 leads because Craigslist returned 403 from the machine
it ran on (it blocks datacenter IPs). That is a feed problem, not a "no deals"
answer. The daily GitHub run tries again from a different machine each
morning. Until a feed works, the lead path is: Zillow FSBO by hand (search
"for sale by owner" + Riverside on Zillow — Zillow blocks bots, so this stays
manual) and driving for dollars (note distressed houses, log them in
`manual_leads_template.csv`, screen with `--batch`).

## What NOT to do

- Do not pay for PropStream, BatchLeads, or any lead list. This automation is
  built to stay $0.
- Do not sign a purchase contract without an assignment clause, and do not
  hide the assignment from the seller.
- Do not switch agents mid-deal. Finish or release the deal first
  (agent_bench.md).
- Do not mix agents: one message, one agent, one deal per row in agents.csv.
  If a draft has no agent stamp or the wrong one, do not send it.
- Do not count a lead as money. Money only exists when a deal closes.
