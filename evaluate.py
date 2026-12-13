import csv
import json
from pipeline import classify
with open("data/tickets.csv",encoding="utf-8") as f:
    rows=[{"id":r["id"],"expected":r["expected_category"],"actual":classify(r)["category"]} for r in csv.DictReader(f)]
correct=sum(r["expected"]==r["actual"] for r in rows)
print(json.dumps({"cases":rows,"correct":correct,"total":len(rows),"accuracy":correct/len(rows)},indent=2))
assert correct==len(rows)
