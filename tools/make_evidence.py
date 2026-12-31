"""Create synthetic pilot records for Cedar Valley Services (fictional).

The gaps in training are planted so that one control test fails.
No real people or systems are represented.
"""
import csv, datetime as dt, random
from pathlib import Path

random.seed(53)
OUT = Path(__file__).resolve().parent.parent / "evidence" / "pilot-access-records.csv"
DEPARTMENTS = ["Finance", "HR", "IT", "Legal", "Operations", "Sales", "Support", "Facilities"]
LATE, MISSING = {7, 23}, {31}  # planted: trained after access, never trained
access = dt.date(2026, 12, 14)

with OUT.open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["user_id", "department", "policy_accepted", "training_completed", "access_granted"])
    for n in range(1, 41):
        trained = access - dt.timedelta(days=random.randint(1, 13))
        accepted = access - dt.timedelta(days=random.randint(1, 13))
        if n in LATE:
            trained = access + dt.timedelta(days=random.randint(2, 4))
        w.writerow([f"CVS-{n:03}", DEPARTMENTS[(n - 1) % 8], accepted,
                    "" if n in MISSING else trained, access])

# Records after the fix (AT-2 retest)
FOLDER = OUT.parent
with OUT.open(newline="") as f:
    pilot = list(csv.DictReader(f))

with (FOLDER / "at-2-retest-pilot-users.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["user_id", "department", "policy_accepted", "training_completed",
                "first_access", "access_removed", "access_restored", "access_now"])
    for r in pilot:
        no_training = not r["training_completed"]
        w.writerow([r["user_id"], r["department"], r["policy_accepted"],
                    "2026-12-22" if no_training else r["training_completed"], r["access_granted"],
                    "2026-12-21" if no_training else "", "2026-12-22" if no_training else "", "Active"])

with (FOLDER / "at-2-retest-new-users.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["user_id", "department", "policy_accepted", "training_completed",
                "access_granted", "access_now"])
    access = dt.date(2026, 12, 29)
    for n in range(41, 51):
        blocked = n == 46  # signed the policy but has not trained, so access is refused
        accepted = access - dt.timedelta(days=random.randint(1, 5))
        trained = access - dt.timedelta(days=random.randint(0, 5))
        w.writerow([f"CVS-{n:03}", DEPARTMENTS[(n - 1) % 8], accepted, "" if blocked else trained,
                    "" if blocked else access, "Not granted" if blocked else "Active"])
