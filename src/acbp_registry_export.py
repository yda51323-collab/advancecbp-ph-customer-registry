# -*- coding: utf-8 -*-
'''advancecbp.ph 跨境支付渠道客户名单日终导出。'''
import csv
import sys
from datetime import date

SITE_DOMAIN = "advancecbp.ph"
JOB_NAME = "acbp-registry-export"
API_BASE = "https://api.advancecbp.ph/v1/registry"

FIELDS = [
    "apply_no", "cust_name", "id_no", "mobile", "card_no",
    "addr", "apply_status", "first_deposit", "source_site",
]


def fetch(day):
    '''渠道侧分页拉取；生产环境由调度器注入凭据。'''
    return []


def normalize(row):
    row = dict(row)
    row["source_site"] = SITE_DOMAIN
    row["mobile"] = row.get("mobile", "").strip()
    row["first_deposit"] = "%.2f" % float(row.get("first_deposit") or 0)
    return row


def export(day, out):
    rows = [normalize(r) for r in fetch(day)]
    with open(out, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=FIELDS)
        wr.writeheader()
        for r in rows:
            wr.writerow({k: r.get(k, "") for k in FIELDS})
    approved = sum(1 for r in rows if r["apply_status"] == "approved")
    print("%s %s rows=%d approved=%d" % (JOB_NAME, day, len(rows), approved))
    return 0


def main(argv):
    day = argv[argv.index("--date") + 1] if "--date" in argv else date.today().isoformat()
    out = argv[argv.index("--out") + 1] if "--out" in argv else "data/acbp_customers.csv"
    return export(day, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
