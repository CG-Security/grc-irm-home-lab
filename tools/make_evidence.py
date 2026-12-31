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
