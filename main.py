#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt."""

from pathlib import Path

ENTRY = """72-HOUR $0-TO-$500 PLAYBOOK. Total: 5 x $100 = $500, paid on delivery via PayPal.
1. H0-4 BUILD: On free GitHub Pages, ship a 1-page demo: a Shopify speed fix, before/after Lighthouse scores. Buyer: Shopify owner whose slow store loses sales.
2. H4-12 FIND: On Reddit r/shopify and Facebook 'Shopify Entrepreneurs', find 30 owners posting about a slow store in the last 7 days. Message: 'Hi [Name], your store loads in 6.2s. I cut similar stores to under 2s in 24h for $100, pay only if mobile Lighthouse hits 90+. Want a free 2-min audit?'
3. H12-36 CLOSE: Send each replier a free Loom audit naming 3 fixes. Offer: '$100, 24h, pay on delivery via PayPal. Reply YES and I start now.'
4. H36-60 DELIVER: With your AI coder, compress images, lazy-load, remove unused apps; re-test Lighthouse; send video proof and invoice.
5. H60-72 COLLECT: Confirm payment, then ask: 'Know another slow store? Same $100 fix.' Repeat until 5 pay = $500 inside 72 hours."""

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
