#!/usr/bin/env python3
"""
reply_handler.py — drafts a reply to whatever a seller or buyer says back.

Jessica pastes the message she received, plus the deal context, and this
prints ONE draft reply. That is all it does.

    python3 reply_handler.py --side seller --address "123 Main St, Riverside" \
        --price 105000 --agent peter-mckernan \
        --message "That price is way too low, I need more"

    python3 reply_handler.py --side buyer --address "123 Main St, Riverside" \
        --price 105000 --agent tyler-hungerford \
        --message "Can you close in 7 days?"

Rules this script will not break:
  - Drafts ONLY. It prints a draft. It sends nothing, to nobody, ever.
  - It never invents an ARV, a price, a repair cost, a fee, or a term.
  - It never agrees to a price or a term. Only Jessica agrees to numbers,
    after she has run them herself.
  - It never claims proof of funds, and never promises a closing date.
    Closing dates belong to the title company, not to this script.
  - The honest assignment disclosure stays in every draft that talks
    about terms, price, or closing: she buys as an investor and may assign
    her purchase contract to another buyer, and the contract says so.
  - If a message does not match any known case, the fallback draft
    acknowledges what they said and asks ONE clarifying question. It never
    guesses what they meant.

Agent stamping (same guardrail as outreach_drafter.py, see ROUTING.md):
  - Every draft is stamped with the agent it belongs to. Pass
    --agent <slug> — one of the four active agents in agent_bench.md.
  - An unknown slug is refused: the script exits with an error instead of
    writing a draft that could go to the wrong agent.
  - With no --agent, the draft is stamped UNASSIGNED and must not go out
    until an agent is picked.

There is deliberately NO --offer flag. This script cannot put a dollar
offer in a draft. If a reply needs a number in it, Jessica writes the
number herself.
"""

import argparse
import re
import sys

# The four active agents (agent_bench.md). Keys are the slugs used with
# --agent. Never add an agent here that is not in agent_bench.md.
AGENTS = {
    "peter-mckernan": ("Peter Mckernan", "Riverside, CA"),
    "tyler-hungerford": ("Tyler Hungerford", "Inland Empire / Riverside"),
    "tyson-robinson": ("Tyson Robinson", "Temecula Valley"),
    "beth-spradley": ("Beth Spradley", "Riverside, CA"),
}

DISCLOSURE = ("One thing to be straight about: I buy as an investor and I "
               "sometimes assign my purchase contract to another buyer "
               "instead of buying it myself — the contract says so.")

DO_NOT_DO = [
    "Never agree to a price or a term in a reply — only Jessica agrees to "
    "numbers, after she has run them herself.",
    "Never invent an ARV, a repair cost, an assignment fee, or a closing date.",
    "Never claim proof of funds she does not have, and never promise a "
    "closing date — the title company sets it.",
    "Never say she is a real estate agent (she is not).",
    "Never pressure someone who said no, asked to stop, or said the house "
    "already sold. Thank them and stop.",
    "Never send a draft without reading it out loud and fixing it in her "
    "own words first.",
]


def _fmt_price(price):
    """Format an asking price for display, or None if not given/usable."""
    if not price:
        return None
    clean = str(price).replace(",", "").replace("$", "").strip()
    if clean.isdigit():
        return f"${int(clean):,}"
    return str(price)


def _ctx(args):
    return {
        "name": args.name or "there",
        "address": args.address or "the property",
        "price": _fmt_price(args.price),
        "arv": _fmt_price(args.arv),
    }


# ---------------------------------------------------------------- drafts
# Each draft function takes the context dict and returns the draft text.
# Nothing here states a dollar offer, a closing date, or a fact Jessica
# has not supplied on the command line.

def _d_interested_seller(c):
    price = f" listed for {c['price']}" if c["price"] else ""
    return (f"Hi {c['name']}, thanks for getting back to me — I'm glad you're "
            f"open to talking about {c['address']}{price}. A couple of quick "
            f"questions so I can run the numbers properly: what's the "
            f"condition of the place, and is there a timeline you need? "
            f"{DISCLOSURE} — Jessica")


def _d_interested_buyer(c):
    price = f" The asking price is {c['price']}." if c["price"] else ""
    return (f"Hi {c['name']}, thanks for reaching out about "
            f"{c['address']}.{price} {DISCLOSURE} What do you usually "
            f"look for in a deal — and what timeline are you working with? "
            f"— Jessica")


def _d_whats_your_offer_seller(c):
    return (f"Hi {c['name']}, good question. I don't want to throw a number "
            f"at you before I know the condition and what you need — a "
            f"number I can't stand behind helps neither of us. What number "
            f"would make it work for you? If I can make the numbers work, "
            f"I'll come back with a real offer. {DISCLOSURE} — Jessica")


def _d_whats_your_offer_buyer(c):
    price = f"The asking price is {c['price']}." if c["price"] else ""
    return (f"Hi {c['name']}, {price} The assignment fee is set in the "
            f"contract and I'll show you the full numbers before anything "
            f"is signed — I don't quote a fee I haven't run. "
            f"{DISCLOSURE} What does your buy box look like for this one? "
            f"— Jessica")


def _d_price_too_low(c):
    return (f"Hi {c['name']}, I hear you — and I don't want to waste your "
            f"time with a number that doesn't work. What number would work "
            f"for you? If I can make it work on my end, I'll come back with "
            f"a real offer. If I can't, I'll tell you straight. "
            f"{DISCLOSURE} — Jessica")


def _d_think_about_it(c):
    return (f"Hi {c['name']}, of course — take the time you need, no "
            f"pressure at all. Is there one main thing you're thinking "
            f"through? If I can answer it, I will. Otherwise I'll check "
            f"back in a few days if that's okay. — Jessica")


def _d_spouse_partner(c):
    return (f"Hi {c['name']}, that makes total sense — it's a big decision "
            f"and it should be a together one. When would be a good time "
            f"for me to check back in, after you've had a chance to talk? "
            f"— Jessica")


def _d_scam(c):
    return (f"Hi {c['name']}, I understand the caution — it's smart to ask. "
            f"I'm not an agent and I'm not a bank: I'm an investor buyer, "
            f"and I sometimes assign my purchase contract to another buyer "
            f"— the contract says so, and you're welcome to have your own "
            f"attorney look at it before you sign anything. No money ever "
            f"changes hands outside of closing through a title company. "
            f"Happy to answer anything else, or to meet in person. — Jessica")


def _d_photos_seller(c):
    return (f"Hi {c['name']}, yes — photos would help me a lot. Could you "
            f"send a few of the inside and outside, especially anything "
            f"that needs work? That lets me run real numbers instead of "
            f"guessing. — Jessica")


def _d_photos_buyer(c):
    return (f"Hi {c['name']}, yes — I'll send over what I have for "
            f"{c['address']}. If there's a photo or a detail I don't have "
            f"yet, I'll say so and get it from the seller rather than "
            f"guessing. {DISCLOSURE} — Jessica")


def _d_already_sold(c):
    return (f"Hi {c['name']}, no problem at all — thanks for letting me "
            f"know, and good luck with it. If anything changes, or if you "
            f"know anyone else thinking of selling, I'm around. — Jessica")


def _d_wrong_number(c):
    return (f"Hi, sorry about that — I must have the wrong number. I was "
            f"trying to reach the owner of {c['address']}. No worries at "
            f"all, and I won't message again. — Jessica")


def _d_how_it_works_seller(c):
    return (f"Hi {c['name']}, happy to explain it plainly. I sign a "
            f"purchase contract as the buyer, for an agreed price. "
            f"{DISCLOSURE} The seller still gets the agreed price at "
            f"closing, through a title company — the assignment only "
            f"changes who the buyer is, not what the seller is paid. "
            f"You're welcome to have an attorney read the contract first. "
            f"What else would you like to know? — Jessica")


def _d_how_it_works_buyer(c):
    return (f"Hi {c['name']}, here's how it works on your side. I hold a "
            f"purchase contract on {c['address']} as the buyer. "
            f"{DISCLOSURE} You step into my place in the contract, pay "
            f"the agreed price plus the assignment fee at closing, and the "
            f"title company handles the closing. I'll show you the full "
            f"numbers before anything is signed. — Jessica")


def _d_close_fast_seller(c):
    return (f"Hi {c['name']}, I move as fast as the title company allows — "
            f"a closing date is theirs to set, not mine, so I won't promise "
            f"you a day I can't control. What timeline do you need? If you "
            f"tell me your deadline, I'll tell you honestly whether I can "
            f"meet it. {DISCLOSURE} — Jessica")


def _d_close_fast_buyer(c):
    return (f"Hi {c['name']}, I can't promise a date — the title company "
            f"sets the closing, not me. What I can do is move fast on my "
            f"end and keep you updated every step. Is 7 days a hard "
            f"deadline for you, or is there some room? {DISCLOSURE} "
            f"— Jessica")


def _d_proof_of_funds_seller(c):
    return (f"Hi {c['name']}, fair question. I don't hold the cash myself — "
            f"I buy as an investor and assign the contract to a cash buyer, "
            f"and the buyer provides proof of funds once we have a deal "
            f"lined up. I won't show you proof I don't have. Once we're "
            f"under contract, you'll see the buyer's proof before closing. "
            f"— Jessica")


def _d_proof_of_funds_buyer(c):
    return (f"Hi {c['name']}, before I share the contract on "
            f"{c['address']}, my buyers usually share proof of funds — a "
            f"bank statement or a letter from their lender. Is that "
            f"something you can send over? {DISCLOSURE} — Jessica")


def _d_fallback(c, message):
    short = message.strip()
    if len(short) > 80:
        short = short[:77] + "..."
    return (f"Hi {c['name']}, thanks for getting back to me. You said "
            f"\"{short}\" — I want to make sure I answer the right thing. "
            f"Could you tell me a bit more about what you mean by that? "
            f"— Jessica")


# ---------------------------------------------------------------- matcher
# Rules are checked in order, first match wins. Each rule names the sides
# it applies to and the draft function for each side. Keep the specific
# cases first (scam, wrong number, not interested) and the broad ones
# (interested) last, so a broad word never swallows a specific case.

def _rx(*patterns):
    return [re.compile(p, re.IGNORECASE) for p in patterns]


RULES = [
    ("wrong-number", "both",
     _rx(r"wrong (number|person)", r"you have the wrong",
         r"who is this", r"i don'?t know you", r"not (the )?owner",
         r"never lived (here|there)", r"don'?t live (here|there)"),
     {"seller": _d_wrong_number, "buyer": _d_wrong_number}),
    ("already-sold-or-not-interested", "both",
     _rx(r"not interested", r"not selling", r"don'?t (want|need) to sell",
         r"already sold", r"under contract", r"sold it",
         r"stop (texting|contacting|messaging|calling)",
         r"remove me", r"take me off", r"do not contact", r"leave me alone"),
     {"seller": _d_already_sold, "buyer": _d_already_sold}),
    ("is-this-a-scam", "both",
     _rx(r"scam", r"fraud", r"is this (a )?legit", r"are you (a )?scam",
         r"too good to be true", r"\bfake\b", r"can'?t trust"),
     {"seller": _d_scam, "buyer": _d_scam}),
    ("proof-of-funds", "both",
     _rx(r"proof of funds", r"proof (you have|of) (the )?(money|cash|funds)",
         r"show me (the )?money", r"bank statement",
         r"do you have (the )?(cash|money|funds)"),
     {"seller": _d_proof_of_funds_seller, "buyer": _d_proof_of_funds_buyer}),
    ("can-you-close-fast", "both",
     _rx(r"close (fast|quick|soon)", r"how (fast|quick|soon)",
         r"how long (to close|until|does it take)", r"close in",
         r"\btimeline\b", r"need (it |to )?(gone|sold|closed) (by|in)",
         r"in 7 days", r"in a week", r"by friday", r"by next week"),
     {"seller": _d_close_fast_seller, "buyer": _d_close_fast_buyer}),
    ("whats-your-offer", "both",
     _rx(r"what'?s your offer", r"how much (will|would|can) you (pay|offer|give)",
         r"what (are|would) you (pay|offer)", r"make me an offer",
         r"your (best )?price", r"what (number|price)",
         r"what'?s (the )?fee", r"assignment fee", r"\bfee\b",
         r"how much is (the )?(fee|assignment)"),
     {"seller": _d_whats_your_offer_seller, "buyer": _d_whats_your_offer_buyer}),
    ("price-too-low", "seller",
     _rx(r"too low", r"lowball", r"insult", r"way (less|below)",
         r"not enough", r"i want more", r"need more", r"higher",
         r"can'?t take (that|less)", r"worth more"),
     {"seller": _d_price_too_low}),
    ("how-does-this-work", "both",
     _rx(r"how does this work", r"how (do|does) (it|this) work",
         r"\bexplain\b", r"what'?s the process",
         r"how (do you|would you) (buy|do)", r"what is (this|wholesaling|assignment)",
         r"never heard of"),
     {"seller": _d_how_it_works_seller, "buyer": _d_how_it_works_buyer}),
    ("need-to-think-about-it", "both",
     _rx(r"think about it", r"need (some )?time", r"let me think",
         r"not sure yet", r"sleep on it", r"need to think"),
     {"seller": _d_think_about_it, "buyer": _d_think_about_it}),
    ("talk-to-spouse-partner", "both",
     _rx(r"talk to (my )?(wife|husband|spouse|partner|family)",
         r"(wife|husband|spouse|partner|family|mom|dad|mother|father|brother|sister)"
         r".*?(talk|discuss|ask|check)",
         r"need to (ask|check with|talk to)"),
     {"seller": _d_spouse_partner, "buyer": _d_spouse_partner}),
    ("send-photos-or-more-info", "both",
     _rx(r"\bphoto", r"\bpicture", r"\bpics?\b",
         r"send (me )?(the )?(photos|pictures|pics)",
         r"can i see"),
     {"seller": _d_photos_seller, "buyer": _d_photos_buyer}),
    ("interested", "both",
     _rx(r"interested", r"i'?m (open|in|down|game)", r"sounds good",
         r"let'?s talk", r"\byes\b", r"\bok(ay)?\b", r"what'?s next",
         r"call me", r"when can (you|we)", r"tell me more", r"more info",
         r"send (me )?(more )?(info|details)"),
     {"seller": _d_interested_seller, "buyer": _d_interested_buyer}),
]


def match_case(message, side):
    """Return (case_id, draft_fn) for the first matching rule, or None."""
    for case_id, sides, patterns, drafts in RULES:
        if sides != "both" and sides != side:
            continue
        if any(p.search(message) for p in patterns):
            return case_id, drafts[side]
    return None


def main():
    p = argparse.ArgumentParser(
        description="Draft a reply to a seller or buyer message (drafts only)")
    p.add_argument("--message", required=True,
                   help="the incoming message, pasted in quotes")
    p.add_argument("--side", required=True, choices=["seller", "buyer"],
                   help="who sent the message")
    p.add_argument("--address", default="the property",
                   help="property address")
    p.add_argument("--price", default=None,
                   help="asking price, e.g. 105000 or $105,000")
    p.add_argument("--arv", default=None,
                   help="after-repair value, only if already known")
    p.add_argument("--name", default=None,
                   help="their name, for the greeting")
    p.add_argument("--agent", default=None,
                   help="agent slug this draft belongs to: " +
                        ", ".join(sorted(AGENTS)))
    args = p.parse_args()

    # Agent stamp: refuse an unknown slug outright, stamp UNASSIGNED if none.
    if args.agent is not None and args.agent not in AGENTS:
        print(f"ERROR: unknown agent slug '{args.agent}'.", file=sys.stderr)
        print(f"Known agents: {', '.join(sorted(AGENTS))}", file=sys.stderr)
        print("Check agent_bench.md and ROUTING.md — do not guess a slug.",
              file=sys.stderr)
        return 2
    if args.agent is None:
        stamp = "AGENT: UNASSIGNED — pick an agent before sending (see agent_bench.md)"
        footer = "Belongs to NO agent yet — do not send until an agent is picked."
    else:
        name, area = AGENTS[args.agent]
        stamp = f"FOR AGENT: {name} — {area}"
        footer = f"Belongs to {name} — do not send to any other agent."

    ctx = _ctx(args)
    matched = match_case(args.message, args.side)
    if matched is None:
        case_id = "off-topic / no match (fallback)"
        draft = _d_fallback(ctx, args.message)
    else:
        case_id, draft_fn = matched
        draft = draft_fn(ctx)

    print(stamp)
    print(f"CASE: {case_id} ({args.side})")
    print()
    print(draft)
    print()
    print(f"--- {footer} ---")
    print("--- do not do ---")
    for rule in DO_NOT_DO:
        print(f"- {rule}")
    print()
    print("DRAFT ONLY — this script sends nothing. Read it out loud, fix it "
          "in your own words, then send it yourself.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
