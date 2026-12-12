#!/usr/bin/env python3
"""New Spark Support Bot — license helper (edits licenses.json in place).

  python3 tools/license.py list
  python3 tools/license.py new  --client "Client Name" --domains shop.com,www.shop.com --plan monthly --days 31
  python3 tools/license.py extend NS-XXXX-XXXX-XXXX --days 30
  python3 tools/license.py revoke NS-XXXX-XXXX-XXXX
  python3 tools/license.py activate NS-XXXX-XXXX-XXXX
Then commit licenses.json to the repo; client sites pick it up within ~10 minutes.
"""
import argparse, datetime as dt, json, os, secrets, sys

ALPHA = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
TZ = dt.timezone(dt.timedelta(hours=3, minutes=30))  # Tehran
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "licenses.json")


def gen_key():
    return "NS-" + "-".join("".join(secrets.choice(ALPHA) for _ in range(4)) for _ in range(3))


def end_of_day(days, start=None):
    d = (start or dt.datetime.now(TZ)) + dt.timedelta(days=days)
    return d.strftime("%Y-%m-%dT23:59:59+03:30")


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save(p, data):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def find(data, key):
    for l in data["licenses"]:
        if l["key"] == key:
            return l
    sys.exit(f"key not found: {key}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "new", "extend", "revoke", "activate"])
    ap.add_argument("key", nargs="?")
    ap.add_argument("--file", default=PATH)
    ap.add_argument("--client")
    ap.add_argument("--domains")
    ap.add_argument("--plan", choices=["trial", "monthly", "permanent"], default="monthly")
    ap.add_argument("--days", type=int, default=31)
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    data = load(a.file)
    now = dt.datetime.now(TZ)
    if a.cmd == "list":
        for l in data["licenses"]:
            exp = l.get("expires")
            state = "REVOKED" if not l.get("active") else ("permanent" if l["plan"] == "permanent" else
                    ("EXPIRED" if dt.datetime.fromisoformat(exp) < now else f"{(dt.datetime.fromisoformat(exp) - now).days}d left"))
            print(f'{l["key"]}  {l["plan"]:9}  {state:12}  {",".join(l["allowed_domains"])}  — {l["client"]}')
        return
    if a.cmd == "new":
        if not a.client or not a.domains:
            sys.exit("--client and --domains are required")
        key = gen_key()
        while any(l["key"] == key for l in data["licenses"]):
            key = gen_key()
        lic = {"key": key, "client": a.client,
               "allowed_domains": [d.strip().lower() for d in a.domains.split(",") if d.strip()],
               "plan": a.plan, "expires": None if a.plan == "permanent" else end_of_day(a.days),
               "active": True, "note": a.note or f"issued {now.date()}"}
        data["licenses"].append(lic)
        save(a.file, data)
        print(json.dumps(lic, ensure_ascii=False, indent=2))
        print(f'\nEmbed: <script src="https://test1see21-dot.github.io/newspark-support-bot/widget.js" data-license="{key}" defer></script>')
        return
    lic = find(data, a.key)
    if a.cmd == "extend":
        cur = dt.datetime.fromisoformat(lic["expires"]) if lic.get("expires") else now
        lic["expires"] = end_of_day(a.days, max(cur, now))
        if lic["plan"] == "trial":
            lic["plan"] = "monthly"
    elif a.cmd == "revoke":
        lic["active"] = False
    elif a.cmd == "activate":
        lic["active"] = True
    save(a.file, data)
    print(json.dumps(lic, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
