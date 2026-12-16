import os

ENTRY = """COLD EMAIL FORMULA (any product) - fill brackets, send in 60 seconds

SUBJECT (pick one):
1. [FirstName], idea for [Company]'s [goal]
2. Saw [trigger] at [Company] - worth a look?
3. How [PeerCompany] fixed [pain] in [X] days
4. [Company]'s [process]: 2 quick wins?

EMAIL:
Hi [FirstName] - saw [Company] [trigger: launched ___ / hiring for ___ / posted ___]. That usually means [pain] is eating [team]'s week. [Product] helps [similar teams] [outcome: cut ___ by X%] in [timeframe], with no [hassle: migration/new hires/long setup].
Proof: [Customer] got [metric] in [days] days.
Reply "send" and I will send a 3-line breakdown for [Company] - no call needed.
- [YourName], [Title], [Product]

FOLLOW-UP (day 3, same thread):
[FirstName], I mapped the breakdown to [Company]'s [process] - 2 fixes inside. Want me to send it, or is [pain] already handled? Either reply helps. - [YourName]

DAY 7 CLOSE:
Should I close your file, [FirstName]? Reply "later" and I will check back next quarter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
