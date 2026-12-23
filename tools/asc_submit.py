#!/usr/bin/env python3
"""Yatzy Mentor i App Store Connect: laddar upp butiksbilderna, kopplar bygget och skickar till granskning.

Miljövariabler: BUILD (byggnummer), RELEASE (MANUAL eller AFTER_APPROVAL), SUBMIT ("true" skickar in, annars bara förbereds allt).
Versionen tas från butik/yatzy/appstore.json, bilderna från butik/yatzy/iphone-<språk>-<n>.png.
Körs från .github/workflows/asc-submit.yml."""
import glob, hashlib, json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asc_iap_prices import all_pages, call

BUNDLE, TYPE = "com.mentor21.yatzy", "APP_IPHONE_61"
LANG = {"en-GB": "en", "sv": "sv", "no": "no", "da": "da", "fi": "fi", "de-DE": "de"}


def patch(kind, id, attrs=None, rel=None):
    d = {"type": kind, "id": id}
    if attrs:
        d["attributes"] = attrs
    if rel:
        d["relationships"] = rel
    return call("PATCH", f"/v1/{kind}/{id}", {"data": d})


def screenshots(loc):
    code = loc["attributes"]["locale"]
    files = sorted(glob.glob(f"butik/yatzy/iphone-{LANG[code]}-?.png"))
    assert len(files) == 6, files
    want = [hashlib.md5(open(f, "rb").read()).hexdigest() for f in files]
    sets = all_pages(f"/v1/appStoreVersionLocalizations/{loc['id']}/appScreenshotSets")[0]
    st = next((s for s in sets if s["attributes"]["screenshotDisplayType"] == TYPE), None)
    if not st:
        st = call("POST", "/v1/appScreenshotSets", {"data": {"type": "appScreenshotSets", "attributes": {"screenshotDisplayType": TYPE},
                  "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": loc["id"]}}}}})["data"]
    path = f"/v1/appScreenshotSets/{st['id']}/appScreenshots"
    old = all_pages(path)[0]
    if [o["attributes"].get("sourceFileChecksum") for o in old] != want:
        for o in old:
            call("DELETE", f"/v1/appScreenshots/{o['id']}")
        for f, md5 in zip(files, want):
            data = open(f, "rb").read()
            n = call("POST", "/v1/appScreenshots", {"data": {"type": "appScreenshots", "attributes": {"fileName": os.path.basename(f), "fileSize": len(data)},
                     "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": st["id"]}}}}})["data"]
            for op in n["attributes"]["uploadOperations"]:
                req = urllib.request.Request(op["url"], method=op["method"], data=data[op["offset"]:op["offset"] + op["length"]],
                                             headers={h["name"]: h["value"] for h in op["requestHeaders"]})
                urllib.request.urlopen(req, timeout=120).read()
            patch("appScreenshots", n["id"], {"uploaded": True, "sourceFileChecksum": md5})
    for _ in range(40):
        now = all_pages(path)[0]
        states = [(s["attributes"].get("assetDeliveryState") or {}).get("state") for s in now]
        if "FAILED" in states or (len(states) == 6 and set(states) == {"COMPLETE"}):
            break
        time.sleep(8)
    print("Bilder", code, [s["attributes"]["fileName"] for s in now], states)
    if len(states) != 6 or set(states) != {"COMPLETE"}:
        sys.exit("Bilderna blev inte klara")


def main():
    version = json.load(open("butik/yatzy/appstore.json", encoding="utf8"))["version"]
    app = call("GET", f"/v1/apps?filter[bundleId]={BUNDLE}")["data"][0]
    v = next(x for x in all_pages(f"/v1/apps/{app['id']}/appStoreVersions?filter[platform]=IOS&limit=20")[0] if x["attributes"]["versionString"] == version)
    print("Version", version, v["attributes"]["appStoreState"])
    if v["attributes"]["appStoreState"] not in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"):
        sys.exit("Versionen är redan inskickad eller släppt")

    locs = all_pages(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")[0]
    base = next(l for l in locs if l["attributes"]["locale"] == "en-GB")["attributes"]
    for l in locs:
        miss = {k: base[k] for k in ("supportUrl", "marketingUrl") if base.get(k) and not l["attributes"].get(k)}
        if miss:
            patch("appStoreVersionLocalizations", l["id"], miss)
            print("Lade till", l["attributes"]["locale"], miss)
        screenshots(l)
    info = next(i for i in all_pages(f"/v1/apps/{app['id']}/appInfos")[0] if i["attributes"].get("appStoreState") != "READY_FOR_SALE")
    il = all_pages(f"/v1/appInfos/{info['id']}/appInfoLocalizations")[0]
    priv = next(l for l in il if l["attributes"]["locale"] == "en-GB")["attributes"].get("privacyPolicyUrl")
    for l in il:
        if priv and not l["attributes"].get("privacyPolicyUrl"):
            patch("appInfoLocalizations", l["id"], {"privacyPolicyUrl": priv})
        print("Integritetslänk", l["attributes"]["locale"], l["attributes"].get("privacyPolicyUrl") or "lade till " + str(priv))

    b = call("GET", f"/v1/builds?filter[app]={app['id']}&filter[version]={os.environ['BUILD']}&filter[preReleaseVersion.version]={version}")["data"]
    if not b or b[0]["attributes"]["processingState"] != "VALID":
        sys.exit("Bygget finns inte eller är inte klart")
    patch("appStoreVersions", v["id"], {"releaseType": os.environ["RELEASE"]}, {"build": {"data": {"type": "builds", "id": b[0]["id"]}}})
    now = call("GET", f"/v1/appStoreVersions/{v['id']}?include=build")
    print("Kopplat bygge", now["included"][0]["attributes"]["version"], "släpps:", now["data"]["attributes"]["releaseType"])
    for i in all_pages(f"/v1/apps/{app['id']}/inAppPurchasesV2")[0]:
        print("Köp i appen", i["attributes"]["productId"], i["attributes"]["state"])

    if os.environ.get("SUBMIT") != "true":
        print("Inget skickat till granskning")
        return
    subs = all_pages(f"/v1/reviewSubmissions?filter[app]={app['id']}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW")[0]
    s = subs[0] if subs else call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
        "relationships": {"app": {"data": {"type": "apps", "id": app["id"]}}}}})["data"]
    if not all_pages(f"/v1/reviewSubmissions/{s['id']}/items")[0]:
        call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
            "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": s["id"]}},
            "appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
    patch("reviewSubmissions", s["id"], {"submitted": True})
    time.sleep(10)
    print("INSKICKAD", call("GET", f"/v1/reviewSubmissions/{s['id']}")["data"]["attributes"],
          call("GET", f"/v1/appStoreVersions/{v['id']}")["data"]["attributes"]["appStoreState"])


main()
