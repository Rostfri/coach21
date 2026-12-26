#!/usr/bin/env python3
"""Visar eller sparar Yatzy Mentors texter i App Store Connect. Skickar aldrig något till granskning.

Texterna tas från butik/yatzy/appstore.json: {"version": "1.1", "locales": {"sv": {"description": ..., "whatsNew": ...}}}.
Saknas versionen byter en redan öppen version nummer, annars skapas den (släpps manuellt). Nya språk läggs till;
namn och undertitel för dem tas från "appInfo".
Körs från .github/workflows/asc-metadata.yml. APPLY=true sparar, annars visas bara nuläget.
BUNDLE=com.mentor21.app visar 21Mentor i stället (bara visning).
"""
import json, os, sys, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asc_iap_prices import all_pages, call

YATZY = "com.mentor21.yatzy"
BUNDLE = os.environ.get("BUNDLE") or YATZY  # andra appar kan bara visas
EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
FIELDS = ("description", "whatsNew", "promotionalText", "keywords")


def main():
    app = call("GET", f"/v1/apps?filter[bundleId]={BUNDLE}")["data"][0]
    vs, _ = all_pages(f"/v1/apps/{app['id']}/appStoreVersions?filter[platform]=IOS&limit=20")
    print("App", app["id"], app["attributes"]["name"], app["attributes"]["primaryLocale"])
    for v in vs:
        a = v["attributes"]
        print("Version", a["versionString"], a["appStoreState"], a.get("releaseType"))
    for b in call("GET", f"/v1/builds?filter[app]={app['id']}&sort=-uploadedDate&limit=5&include=preReleaseVersion,buildBetaDetail").get("data", []):
        a = b["attributes"]
        print("Bygge", a["version"], a["processingState"], a["uploadedDate"], "krypteringsfråga besvarad:", a.get("usesNonExemptEncryption") is not None)
        print("   TestFlight", call("GET", f"/v1/builds/{b['id']}/buildBetaDetail")["data"]["attributes"])
    try:
        for u in sorted(all_pages(f"/v1/apps/{app['id']}/buildUploads?limit=50")[0], key=lambda u: u["attributes"].get("createdDate") or "", reverse=True)[:4]:
            print("Uppladdning", json.dumps(u["attributes"], ensure_ascii=False))
    except (urllib.error.HTTPError, SystemExit) as e:
        print("Uppladdning: kunde inte läsas", e)
    for g in all_pages(f"/v1/apps/{app['id']}/betaGroups")[0]:
        print("Testgrupp", {k: g["attributes"].get(k) for k in ("name", "isInternalGroup", "hasAccessToAllBuilds")})
    infos, _ = all_pages(f"/v1/apps/{app['id']}/appInfos")
    for i in infos:
        for l in all_pages(f"/v1/appInfos/{i['id']}/appInfoLocalizations")[0]:
            print("Appinfo", i["attributes"].get("appStoreState"), {k: l["attributes"].get(k) for k in ("locale", "name", "subtitle")})

    def show(v):
        for l in all_pages(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")[0]:
            print("-----", v["attributes"]["versionString"], json.dumps({k: l["attributes"].get(k) for k in ("locale",) + FIELDS}, ensure_ascii=False))
            for x in all_pages(f"/v1/appStoreVersionLocalizations/{l['id']}/appScreenshotSets")[0]:
                shots = all_pages(f"/v1/appScreenshotSets/{x['id']}/appScreenshots")[0]
                print("   Bilder", l["attributes"]["locale"], x["attributes"]["screenshotDisplayType"], [(q["attributes"]["fileName"], (q["attributes"].get("assetDeliveryState") or {}).get("state")) for q in shots])

    if os.environ.get("APPLY") != "true":
        for v in vs:
            show(v)
        return
    if BUNDLE != YATZY:
        sys.exit("Bara Yatzy Mentors texter kan sparas härifrån")
    data = json.load(open("butik/yatzy/appstore.json", encoding="utf8"))
    v = next((x for x in vs if x["attributes"]["versionString"] == data["version"]), None)
    if v and v["attributes"]["appStoreState"] not in EDITABLE:
        sys.exit("Versionen går inte att ändra: " + v["attributes"]["appStoreState"])
    if not v:
        v = next((x for x in vs if x["attributes"]["appStoreState"] in EDITABLE), None)
        if v:
            call("PATCH", f"/v1/appStoreVersions/{v['id']}", {"data": {"type": "appStoreVersions", "id": v["id"],
                 "attributes": {"versionString": data["version"]}}})
            print("Bytte versionsnummer", v["attributes"]["versionString"], "->", data["version"])
            v["attributes"]["versionString"] = data["version"]
    if not v:
        v = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
            "attributes": {"platform": "IOS", "versionString": data["version"], "releaseType": "MANUAL"},
            "relationships": {"app": {"data": {"type": "apps", "id": app["id"]}}}}})["data"]
        print("Skapade version", data["version"])
    info = next((i for i in all_pages(f"/v1/apps/{app['id']}/appInfos")[0] if i["attributes"].get("appStoreState") in EDITABLE), None)
    if data.get("appInfo") and info:
        have = {l["attributes"]["locale"]: l["id"] for l in all_pages(f"/v1/appInfos/{info['id']}/appInfoLocalizations")[0]}
        for loc, a in data["appInfo"].items():
            if loc in have:
                call("PATCH", f"/v1/appInfoLocalizations/{have[loc]}", {"data": {"type": "appInfoLocalizations", "id": have[loc], "attributes": a}})
            else:
                call("POST", "/v1/appInfoLocalizations", {"data": {"type": "appInfoLocalizations", "attributes": {"locale": loc, **a},
                     "relationships": {"appInfo": {"data": {"type": "appInfos", "id": info["id"]}}}}})
            print("Namn och undertitel sparat:", loc)
    locs = {l["attributes"]["locale"]: l for l in all_pages(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")[0]}
    for loc, texts in data["locales"].items():
        if loc not in locs:
            call("POST", "/v1/appStoreVersionLocalizations", {"data": {"type": "appStoreVersionLocalizations",
                 "attributes": {"locale": loc, **texts},
                 "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
            print("Nytt språk:", loc)
            continue
        call("PATCH", f"/v1/appStoreVersionLocalizations/{locs[loc]['id']}",
             {"data": {"type": "appStoreVersionLocalizations", "id": locs[loc]["id"], "attributes": texts}})
        print("Sparat:", loc, list(texts))
    show(v)


main()
