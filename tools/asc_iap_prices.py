#!/usr/bin/env python3
"""Sätter priserna för 21Mentor Pro i App Store per land via App Store Connect API.

Sverige är bas (49 kr). Länder med låg köpkraft får samma prisnivå som USD 1,99
(cirka 20 kr) eller USD 2,99 (cirka 30 kr), översatt till varje lands egen valuta
med Apples egna motsvarande prispunkter. Övriga länder följer Apples omräkning från 49 kr.

Körs från GitHub Actions (.github/workflows/asc-prices.yml). Miljövariabler:
ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_P8, APPLY ("true" för att spara, annars bara visa).
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request

import jwt  # PyJWT

API = "https://api.appstoreconnect.apple.com"
# Standard: 21Mentor Pro. För Yatzy Mentor Pro: IAP_ID=6849907131 BASE_PRICE=29 LOW_USD=0.99 MID_USD=1.99 POL_USD=1.99
IAP_ID = os.environ.get("IAP_ID") or "6849775181"
BASE = ("SWE", os.environ.get("BASE_PRICE") or "49")

LOW = """IND IDN VNM PHL PAK EGY NGA COL BGD KEN MAR UKR PER AGO TCD COM COG COD DJI ERI GMB GIN
HTI LBR MOZ RWA SLE SOM UGA ZMB ZWE NPL KHM LAO KGZ TJK TKM NIC HND PNG SLB VUT LBN VEN BEN BFA CAF
GNB MLI NER TGO SEN CIV CMR ETH GHA TZA MMR LKA UZB BOL""".split()
MID = """BRA MEX CHL ZAF MYS THA ROU HUN TUR ARG ALB ARM BLR BIH MKD MDA ECU GTM SLV DOM TUN BWA NAM
CPV FJI RUS SRB GEO AZE KAZ MNG IRQ JOR PRY CRI GAB""".split()
TIERS = {}
for usd, terrs in ((os.environ.get("LOW_USD") or "1.99", LOW), (os.environ.get("MID_USD") or "2.99", MID), (os.environ.get("POL_USD") or "3.99", ["POL"])):
    TIERS.setdefault(usd, []).extend(terrs)


def token():
    now = int(time.time())
    return jwt.encode(
        {"iss": os.environ["ASC_ISSUER_ID"], "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"},
        os.environ["ASC_KEY_P8"],
        algorithm="ES256",
        headers={"kid": os.environ["ASC_KEY_ID"], "typ": "JWT"},
    )


def call(method, path, body=None):
    url = path if path.startswith("http") else API + path
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None)
    req.add_header("Authorization", "Bearer " + token())
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, method, url, "\n", e.read().decode()[:3000])
        raise


def all_pages(path):
    out, inc = [], []
    while path:
        d = call("GET", path)
        out += d.get("data", [])
        inc += d.get("included", [])
        path = d.get("links", {}).get("next")
    return out, inc


def territory_of(item):
    return (item.get("relationships", {}).get("territory", {}).get("data") or {}).get("id")


def points(territories):
    q = urllib.parse.urlencode({"filter[territory]": ",".join(territories), "include": "territory", "limit": 200})
    data, _ = all_pages(f"/v2/inAppPurchases/{IAP_ID}/pricePoints?{q}")
    return data


def find_point(territory, price):
    pts = points([territory])
    for p in pts:
        if abs(float(p["attributes"]["customerPrice"]) - float(price)) < 0.001:
            return p
    prices = sorted(float(p["attributes"]["customerPrice"]) for p in pts)
    sys.exit(f"Hittade ingen prispunkt {price} i {territory}. Närmaste: {[x for x in prices if abs(x - float(price)) < 10]}")


def equalizations(point_id):
    q = urllib.parse.urlencode({"include": "territory", "limit": 200})
    data, _ = all_pages(f"/v1/inAppPurchasePricePoints/{point_id}/equalizations?{q}")
    return {territory_of(p): p for p in data}


def main():
    apply = os.environ.get("APPLY") == "true"
    base_point = find_point(*BASE)
    manual = {BASE[0]: base_point}
    missing = []
    for usd, terrs in TIERS.items():
        usa = find_point("USA", usd)
        eq = equalizations(usa["id"])
        eq["USA"] = usa
        for t in terrs:
            if t in eq:
                manual[t] = eq[t]
            else:
                missing.append(t)
    print(f"Bas: {BASE[0]} {base_point['attributes']['customerPrice']}")
    for usd, terrs in TIERS.items():
        row = [f"{t} {manual[t]['attributes']['customerPrice']}" for t in terrs if t in manual]
        print(f"Nivå USD {usd} ({len(row)} länder): " + ", ".join(row))
    if missing:
        print("Finns inte i App Store / hoppas över:", " ".join(missing))

    if not apply:
        print("\nTorrkörning: inget sparat. Kör med APPLY=true för att spara.")
        return

    included, refs = [], []
    for i, (t, p) in enumerate(manual.items()):
        lid = f"${{price{i}}}"
        refs.append({"type": "inAppPurchasePrices", "id": lid})
        included.append({
            "type": "inAppPurchasePrices", "id": lid,
            "attributes": {"startDate": None},
            "relationships": {
                "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": IAP_ID}},
                "inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": p["id"]}},
            },
        })
    body = {
        "data": {
            "type": "inAppPurchasePriceSchedules",
            "relationships": {
                "inAppPurchase": {"data": {"type": "inAppPurchases", "id": IAP_ID}},
                "baseTerritory": {"data": {"type": "territories", "id": BASE[0]}},
                "manualPrices": {"data": refs},
            },
        },
        "included": included,
    }
    res = call("POST", "/v1/inAppPurchasePriceSchedules", body)
    print("\nSparat. Prisschema:", res.get("data", {}).get("id"))


if __name__ == "__main__":
    main()
