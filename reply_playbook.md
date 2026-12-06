# Reply playbook — what to say when a seller or buyer writes back

One page. `reply_handler.py` drafts the reply; you read it, fix it in your
own words, and send it yourself. It sends nothing.

## Run it

```bash
python3 reply_handler.py --side seller --address "123 Main St, Riverside" \
    --price 105000 --agent peter-mckernan --message "That price is way too low"
```

`--side` is `seller` or `buyer`. `--address` and `--price` are the deal
context. `--name` adds their name to the greeting. `--arv` only if you
already know it — never guess one. `--agent` stamps the draft with the
agent the deal belongs to (peter-mckernan, tyler-hungerford,
tyson-robinson, beth-spradley). Unknown slug = refused. No `--agent` =
UNASSIGNED, do not send until an agent is picked. There is no `--offer`
flag on purpose: this script cannot put a dollar offer in a draft.

## The cases

| They say | The draft should do | Never |
|---|---|---|
| Interested / wants more info | Thank them, ask 1–2 real questions (condition, timeline, what they need) | Never invent condition or details |
| "What's your offer?" / "What's the fee?" | Ask what number they need; say you'll come back with a real offer | Never state a dollar offer or fee |
| Price too low | Hear them, ask what number works, promise a straight yes/no | Never raise the price or agree to one |
| Need to think about it | No pressure, ask what the main thing is, offer a check-back time | Never push or set a fake deadline |
| Talk to spouse / partner | It's a together decision, ask when to check back | Never go around the partner |
| "Is this a scam?" | Explain plainly, offer attorney review, no money outside title | Never get defensive, never pressure |
| Send photos / more info | Seller: ask for photos. Buyer: send what you have, say what you don't | Never send photos you don't have |
| Already sold / not interested | Thank them, close politely, stop | Never message again after a no |
| Wrong number | Apologise, stop | Never push |
| "How does this work?" | Plain explanation: contract as buyer, may assign, seller still gets the agreed price at closing through title | Never hide the assignment |
| Can you close fast? | Move fast, but the title company sets the date — ask their deadline | Never promise a date |
| Proof of funds | Seller: the buyer provides it once under contract, you don't hold the cash. Buyer: ask them to share theirs before the contract | Never claim proof you don't have |
| Anything else / off-topic | Acknowledge what they said, ask ONE clarifying question | Never guess what they meant |

## What every draft must never do

- Agree to a price or a term. Only you agree to numbers, after you run them.
- Invent an ARV, a repair cost, a fee, or a closing date.
- Claim proof of funds, or promise a closing date (the title company sets it).
- Say you are a real estate agent. You are an investor buyer.
- Hide that you may assign the contract. The disclosure stays in every
  draft that talks about terms, price, or closing.

## Example exchanges

**Seller — interested**
> Them: "Yeah I'm interested, tell me more about how this works"
> Draft: thanks them, asks condition + timeline, includes the assignment
> disclosure, asks what they'd need to make it work.

**Seller — price too low**
> Them: "That price is way too low, I need more"
> Draft: "I hear you — what number would work for you? If I can make it
> work on my end, I'll come back with a real offer. If I can't, I'll tell
> you straight."

**Seller — "is this a scam?"**
> Them: "Is this a scam? How do I know you're legit?"
> Draft: explains plainly (investor buyer, may assign, contract says so,
> attorney can review, no money outside title company), offers to meet in
> person, no pressure.

**Buyer — photos**
> Them: "Can you send photos of the inside?"
> Draft: sends what you have for that address; if a photo doesn't exist,
> says so and gets it from the seller instead of guessing.

**Buyer — close in 7 days**
> Them: "Can you close in 7 days?"
> Draft: can't promise a date (title company sets it), will move fast and
> keep them updated, asks if 7 days is a hard deadline.

**Off-topic**
> Them: "Do you know a good plumber?"
> Draft (fallback): thanks them, repeats back what they said, asks one
> clarifying question — never guesses what they meant.

## Buyer drafts — the FIRST message to a cash buyer (not a reply)

This is `outreach_drafter.py --side buyer`, not the reply handler. It drafts
the first message to a cash buyer from `buyers.csv` about a deal that passed
the screener. It replaces Facebook for resale — she does not post on
Facebook; disposition goes to the cash buyers by email/text. Same rules as
every other draft: drafts only, never sends; same agent stamp (unknown slug
refused, no `--agent` = UNASSIGNED). Run it like this:

```bash
python3 outreach_drafter.py --side buyer --name "Marcus" \
    --address "123 Main St, Riverside" --price 105000 --arv 250000 \
    --agent tyler-hungerford
```

`--arv` only if you already know it — never guess one. Without `--arv` the
draft says nothing about ARV. The draft never claims the property is already
under contract: it says you are lining the deal up and will send the numbers
once the contract is in hand.

**Send a buyer draft only once the property is under contract.** The draft
names the seller's address, and that address must not reach a buyer before
then (buyers.md). When the buyer replies, come back here and use the reply
handler with `--side buyer`.

### Examples

**Buyer — first message, ARV known**
> Draft to Marcus (Tyler Hungerford's lane): "I'm lining up a deal on 123
> Main St, Riverside. The asking price is $105,000. The after-repair value
> I have is $250,000. I'm looking for a cash buyer for it — would you want
> to see the numbers once I have the contract in hand? … If it fits your
> buy box, what do you usually look for, and can you share proof of funds?"

**Buyer — first message, ARV not known yet**
> Draft to Dana (Beth Spradley's lane): same message, no ARV sentence at
> all — "The asking price is $98,000. I'm looking for a cash buyer for
> it…" It asks the same two things (buy box, proof of funds) and says
> nothing it does not know.

**Buyer — follow-up (no reply yet)**
> `outreach_drafter.py --side buyer --channel followup …`: "Just checking
> in — no pressure at all. If you're still looking for deals in Riverside,
> I'd love to send the numbers over once the contract is in hand."
