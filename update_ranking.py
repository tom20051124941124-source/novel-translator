import json, urllib.request, datetime, re
out = {"updated": datetime.date.today().isoformat(), "orders": {}}
for order in ["weekly", "hyoka", "favnovelcnt", "new"]:
    url = f"https://api.syosetu.com/novelapi/api/?out=json&order={order}&lim=60&of=t-n-w-ga"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    out["orders"][order] = {"total": data[0]["allcount"], "list": [
        {"code": x["ncode"].lower(), "title": x["title"], "writer": x["writer"],
         "eps": x.get("general_all_no", 0)} for x in data[1:]]}
try:
    old = json.load(open("ranking.json"))
    zh = {n["code"]: n["zh"] for o in old["orders"].values() for n in o["list"] if n.get("zh")}
    for o in out["orders"].values():
        for n in o["list"]:
            if zh.get(n["code"]):
                n["zh"] = zh[n["code"]]
except Exception:
    pass
json.dump(out, open("ranking.json", "w"), ensure_ascii=False)
print("updated", out["updated"])
