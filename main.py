"""
Gold's case rests on buyers who never need to sell: central banks keep adding
tonnage while leveraged Bitcoin longs get wiped out in a single week.
This entry bets on patience over momentum — and admits gold earns nothing,
it simply refuses to lose.
"""
import os

ENTRY = "Gold: central banks buy record tonnage; Bitcoin just lost 19% in a week on $3.7B of liquidations \u2014 gold only holds, but holding wins."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
