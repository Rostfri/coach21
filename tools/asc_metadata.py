#!/usr/bin/env python3
"""Visar eller sparar Yatzy Mentors texter i App Store Connect. Skickar aldrig något till granskning.

Texterna tas från butik/yatzy/appstore.json: {"version": "1.1", "locales": {"sv": {"description": ..., "whatsNew": ...}}}.
Saknas versionen skapas den (släpps manuellt). Språk som inte finns i appen hoppas över.
Körs från .github/workflows/asc-metadata.yml. APPLY=true sparar, annars visas bara nuläget.
"""
import json, os, sys, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asc_iap_prices import all_pages, call

BUNDLE = "com.mentor21.yatzy"
EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
FIELDS = ("description", "whatsNew", "promotionalText", "keywords")


def main():
    app = call("GET", f"/v1/apps?filter[bundleId]={BUNDLE}")["data"][0]
    vs, _ = all_pages(f"/v1/apps/{app['id']}/appStoreVersions?filter[platform]=IOS&limit=20")
    print("App", app["id"], app["attributes"]["name"], app["attributes"]["primaryLocale"])
    for v in vs:
        a = v["attributes"]
        print("Version", a["versionString"], a["appStoreState"], a.get("releaseType"))
    infos, _ = all_pages(f"/v1/apps/{app['id']}/appInfos")
    for i in infos:
        for l in all_pages(f"/v1/appInfos/{i['id']}/appInfoLocalizations")[0]:
            print("Appinfo", i["attributes"].get("appStoreState"), {k: l["attributes"].get(k) for k in ("locale", "name", "subtitle")})

    def show(v):
        for l in all_pages(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")[0]:
            print("-----", v["attributes"]["versionString"], json.dumps({k: l["attributes"].get(k) for k in ("locale",) + FIELDS}, ensure_ascii=False))

    if os.environ.get("APPLY") != "true":
        for v in vs:
            show(v)
        return
    data = json.load(open("butik/yatzy/appstore.json", encoding="utf8"))
    v = next((x for x in vs if x["attributes"]["versionString"] == data["version"]), None)
    if v and v["attributes"]["appStoreState"] not in EDITABLE:
        sys.exit("Versionen går inte att ändra: " + v["attributes"]["appStoreState"])
    if not v:
        busy = [x["attributes"]["versionString"] for x in vs if x["attributes"]["appStoreState"] in EDITABLE]
        if busy:
            sys.exit(f"En annan version är redan öppen för ändring: {busy}")
        v = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
            "attributes": {"platform": "IOS", "versionString": data["version"], "releaseType": "MANUAL"},
            "relationships": {"app": {"data": {"type": "apps", "id": app["id"]}}}}})["data"]
        print("Skapade version", data["version"])
    locs = {l["attributes"]["locale"]: l for l in all_pages(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")[0]}
    for loc, texts in data["locales"].items():
        if loc not in locs:
            print("Språket finns inte i App Store, hoppas över:", loc)
            continue
        call("PATCH", f"/v1/appStoreVersionLocalizations/{locs[loc]['id']}",
             {"data": {"type": "appStoreVersionLocalizations", "id": locs[loc]["id"], "attributes": texts}})
        print("Sparat:", loc, list(texts))
    show(v)


main()
