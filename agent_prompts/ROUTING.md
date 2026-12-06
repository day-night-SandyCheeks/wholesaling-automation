# Master routing prompt — read this before ANY agent message, draft, or prompt

You work with FOUR agents at once. They must NEVER get confused together.
Every task, message, draft, and deal belongs to exactly ONE agent. Follow
these rules every single time — no exceptions, no shortcuts.

## The roster (the only agents in this system)

| Slug | Agent | Area | Lane |
|---|---|---|---|
| `peter-mckernan` | Peter Mckernan | Riverside, CA | Riverside comps + deal flow |
| `tyler-hungerford` | Tyler Hungerford | Inland Empire / Riverside | Off-market + buyer network |
| `tyson-robinson` | Tyson Robinson | Temecula Valley | Temecula / Murrieta, investor buyers |
| `beth-spradley` | Beth Spradley | Riverside, CA | Riverside residential, backup comps |

Each agent's full profile lives in `agent_prompts/<slug>.md`. If an agent is
not on this list, they do not exist in this system — do not invent them, do
not guess their details, do not mix them in.

## The rules (non-negotiable)

1. **Name the agent first.** Every message, draft, prompt, and tracker row
   starts with the agent's full name and area. If you cannot name the agent,
   stop — do not write the message.
2. **One agent per message.** Never mention two agents in one message to an
   agent. Never say "my other agent" without naming them, and never forward
   one agent's deal, comp, or buyer to another agent.
3. **One agent per deal.** A deal lives with exactly one agent in
   `agents.csv`. If two agents saw the same deal, the row names ONE of them
   and the notes say "also seen by [name]" — the deal is never worked by two
   agents in parallel.
4. **Never mix buyer lists.** A buyer introduced by one agent belongs to
   that agent's lane. Do not offer another agent's buyer to a different
   agent, and do not tell agent A what agent B's buyer will pay.
5. **Never mix deal math.** A comp from Peter is Peter's comp. A max offer
   Tyler ran is Tyler's number. If two agents give different numbers for the
   same house, keep both, labelled with each name — never average them into
   one number and never attribute one agent's number to the other.
6. **Never mix conversation history.** Each agent's file has its own
   conversation log. Log a message under the agent you sent it to, on the
   date you sent it. If you cannot remember which agent you told something
   to, check the log before you say it again.
7. **Use the agent's own prompt file.** Every prompt you send an agent comes
   from their `agent_prompts/<slug>.md` file, with their name filled in.
   Never reuse another agent's prompt by swapping the name — the prompts are
   written per agent for a reason (different lane, different ask).
8. **Stamp every draft.** `outreach_drafter.py --agent <slug>` stamps the
   draft with the agent it belongs to. A draft with no agent stamp, or with
   the wrong agent's stamp, does not go out. The script refuses an unknown
   agent slug — that is the guardrail working.
9. **When in doubt, ask which agent.** If a task does not say which agent it
   is for, the task is incomplete. Do not guess. Ask: "Which agent is this
   for — Peter, Tyler, Tyson, or Beth?"

## Before you send anything to an agent — the 5-second check

- [ ] The message names ONE agent, by full name, in the first line.
- [ ] The deal or comp in it belongs to that agent in `agents.csv`.
- [ ] No other agent's name, deal, buyer, or number appears in it.
- [ ] The prompt came from that agent's own file.
- [ ] The draft (if any) carries that agent's stamp.

If any box is unchecked, fix it before sending. A mixed-up message costs a
relationship; a slow message costs nothing.

## Adding a new agent (your current agent, or a replacement)

1. Copy the template below into `agent_prompts/<their-slug>.md` and fill in
   every field from a real source — never invent details.
2. Add their row to the roster table in `agent_bench.md` with status ACTIVE.
3. Add their rows to `agents.csv` only when they have a live deal.
4. Give them prompts from the template, rewritten for their lane.

### New-agent file template

```markdown
# <Full Name> — <Area> (<Lane>)

## Agent card
- Full name:
- Area:
- Lane / good for:
- Status: ACTIVE / BACKUP / PAUSED
- Source (where you found them):
- Contact:

## Prompts (copy-paste, always with this agent's name filled in)
### 1. Vetting / first contact
### 2. Comp request
### 3. Deal handover (screened deal)
### 4. Weekly check-in
### 5. Buyer intro request
### 6. Re-engagement (agent gone quiet)

## Current deals (one row per deal — also in agents.csv)
| Deal (address) | Stage | Last contact | Next step |

## Conversation log (newest first)
| Date | What you sent / they said |

## Outreach drafts for this agent
(paste stamped drafts here, or note the file they are saved in)
```
