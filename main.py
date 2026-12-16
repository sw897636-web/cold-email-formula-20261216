import os

ENTRY = """Fill the [brackets] - a minute per prospect, any product.

SUBJECT - pick one (under 45 chars):
1. [First name], [process] at [Company]?
2. [Company]: [outcome] in [timeframe]?
3. [First name] - [trigger] at [Company]?
4. How [Similar company] hit [metric result]

Hi [First name] - saw [Company] just [trigger: launched X / hired a Y]. Teams at that stage hit [pain: e.g. leads going cold] - is that on your plate?

We help [team type] get [outcome] in [timeframe] without [usual cost]. [Similar company] got [metric result: e.g. 38% fewer manual follow-ups] with [Product].

Worth 30 seconds? Reply "send" and I'll email a 3-line example built for [Company] - no call, no deck.

[Your name], [Role] at [Product]

FOLLOW-UP (3 days later):
Hi [First name] - nudging you on the 3-line [Company] example. Worth checking either way: [pain] usually traces back to [common cause]. Reply "send" and the example's yours; if timing's off, no reply needed - this is my last note.
- [Your name]
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
