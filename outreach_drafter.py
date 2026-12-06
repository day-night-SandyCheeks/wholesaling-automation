#!/usr/bin/env python3
"""
outreach_drafter.py — writes the first message to a seller, from a lead.

This drafts TEXT. It does not send anything. Jessica reads it, fixes it in her
own words, and sends it herself. Nothing here contacts a seller automatically.

Honesty rules baked into every draft:
  - She is an investor buyer, not an agent, not a bank, not a charity.
  - She says plainly she may assign her purchase contract to another buyer
    (California: you sell the CONTRACT, not the house — and the contract must
    have an assignment clause).
  - No fake urgency, no "cash today" unless she really has the buyer lined up,
    no promise she cannot keep.

Agent stamping (so agents never get confused together):
  - Every draft is stamped with the agent it belongs to. Pass
    `--agent <slug>` — one of the four active agents in agent_bench.md.
  - An unknown slug is refused: the script exits with an error instead of
    writing a draft that could go to the wrong agent. That is the guardrail.
  - With no --agent, the draft is stamped UNASSIGNED and must not go out
    until an agent is picked. Nothing is ever drafted without a stamp.

Usage:
  python3 outreach_drafter.py --name "Ms. Johnson" --address "123 Main St, Riverside" \
      --price 105000 --channel text --agent peter-mckernan
  python3 outreach_drafter.py --name "Ms. Johnson" --address "123 Main St, Riverside" \
      --price 105000 --channel voicemail --agent tyler-hungerford
"""

import argparse
import sys

# The four active agents (agent_bench.md). Keys are the slugs used with
# --agent. Never add an agent here that is not in agent_bench.md.
AGENTS = {
    "peter-mckernan": ("Peter Mckernan", "Riverside, CA"),
    "tyler-hungerford": ("Tyler Hungerford", "Inland Empire / Riverside"),
    "tyson-robinson": ("Tyson Robinson", "Temecula Valley"),
    "beth-spradley": ("Beth Spradley", "Riverside, CA"),
}

TEXT_TEMPLATE = """Hi {name}, I'm Jessica — I buy houses in Riverside as an investor. I saw your place at {address} listed for {price}. I'm interested and I can move fast, no banks and no long waiting. One thing to be straight about: I buy as an investor and I sometimes assign my purchase contract to another buyer instead of buying it myself — that's how I work, and the contract would say so. If you're open to talking, what would you need to make it work? — Jessica"""

VOICEMAIL_TEMPLATE = """Hi {name}, this is Jessica, I buy houses in Riverside. I saw your place at {address} and I'm interested. I want to be straight with you: I buy as an investor, and I sometimes assign my purchase contract to another buyer — the contract says so. If you're open to a quick chat about what you'd need to make it work, my number is [YOUR NUMBER]. Thanks!"""

FOLLOWUP_TEMPLATE = """Hi {name}, Jessica again about {address}. Just checking in — no pressure at all. If the timing isn't right, I understand. If you are open to it, I'd love a quick chat about what you'd need. — Jessica"""

DO_NOT_SAY = [
    "Never say you are a real estate agent (you are not).",
    "Never say 'I will pay cash today' unless a cash buyer is already lined up.",
    "Never promise a closing date you cannot control — the title company sets it.",
    "Never tell a seller the house is worth less than you believe, or hide that you may assign the contract.",
    "Never negotiate for someone else or represent the seller to a buyer — in California that is brokerage and needs a license.",
]


def main():
    p = argparse.ArgumentParser(description="Draft the first message to a seller")
    p.add_argument("--name", required=True, help="seller name (or 'there' if unknown)")
    p.add_argument("--address", required=True, help="property address")
    p.add_argument("--price", required=True, help="asking price, e.g. 105000 or $105,000")
    p.add_argument("--channel", choices=["text", "voicemail", "followup"],
                   default="text")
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

    price = args.price
    if price.replace(",", "").replace("$", "").isdigit():
        price = f"${int(price.replace(',', '').replace('$', '')):,}"
    ctx = {"name": args.name, "address": args.address, "price": price}

    print(stamp)
    print()
    if args.channel == "text":
        print(TEXT_TEMPLATE.format(**ctx))
    elif args.channel == "voicemail":
        print(VOICEMAIL_TEMPLATE.format(**ctx))
    else:
        print(FOLLOWUP_TEMPLATE.format(**ctx))
    print()
    print(f"--- {footer} ---")
    print("--- do not say ---")
    for rule in DO_NOT_SAY:
        print(f"- {rule}")
    print()
    print("Read it out loud, fix it in your own words, then send it yourself.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
