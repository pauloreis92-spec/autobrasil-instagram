# atualizado 29/11
"""Coleta métricas reais do @auto_brasil2 (alcance, salvamentos, compartilhamentos, respostas de story, votos de enquete, seguidores)
e grava em dados/. Roda todo dia no GitHub Actions. A rotina de conteúdo lê esses arquivos para decidir o que repetir e o que mudar."""
import json, os, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
IG_ID = "17841403091421343"; API = "https://graph.facebook.com/v23.0"; TOKEN = os.environ["IG_TOKEN"]
BRT = timezone(timedelta(hours=-3))
def get(path, **p):
    p["access_token"] = TOKEN
    try:
        with urllib.request.urlopen(f"{API}/{path}?" + urllib.parse.urlencode(p), timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {"erro": e.read().decode()[:300]}
def insights(mid, metricas):
    out = {}
    for m in metricas:  # uma por vez: se uma métrica não existir para o tipo, as outras continuam
        d = get(f"{mid}/insights", metric=m)
        if "data" in d and d["data"]: out[m] = d["data"][0]["values"][0]["value"] if "values" in d["data"][0] else d["data"][0].get("total_value", {}).get("value")
    return out
hoje = datetime.now(BRT)
os.makedirs("dados", exist_ok=True)
conta = get(IG_ID, fields="followers_count,follows_count,media_count")
hist_p = "dados/seguidores.json"; hist = json.load(open(hist_p)) if os.path.exists(hist_p) else []
hist = [h for h in hist if h["data"] != hoje.strftime("%Y-%m-%d")] + [{"data": hoje.strftime("%Y-%m-%d"), **{k: conta.get(k) for k in ("followers_count", "follows_count", "media_count")}}]
json.dump(hist[-400:], open(hist_p, "w"), indent=1)
posts = []
d = get(f"{IG_ID}/media", fields="id,caption,media_product_type,media_type,timestamp,permalink,like_count,comments_count", limit=40)
for m in d.get("data", []):
    if datetime.fromisoformat(m["timestamp"].replace("+0000", "+00:00")) < hoje - timedelta(days=30): continue
    tipo = m.get("media_product_type")
    m["insights"] = insights(m["id"], ["reach", "saved", "shares", "total_interactions", "views"] if tipo == "FEED" else ["reach", "saved", "shares", "total_interactions", "views", "ig_reels_avg_watch_time"])
    pa = get(f"{m['id']}/poll_attachment")
    if pa.get("poll_attachment"): m["enquete"] = pa["poll_attachment"]
    m["caption"] = (m.get("caption") or "")[:120]; posts.append(m)
stories = []
for s in get(f"{IG_ID}/stories", fields="id,timestamp,permalink,media_type").get("data", []):
    s["insights"] = insights(s["id"], ["reach", "replies", "shares", "total_interactions", "navigation", "views"]); stories.append(s)
st_p = "dados/stories.json"; old = json.load(open(st_p)) if os.path.exists(st_p) else []
ids = {s["id"] for s in stories}; allst = [s for s in old if s["id"] not in ids] + stories
json.dump(allst[-300:], open(st_p, "w"), ensure_ascii=False, indent=1)
json.dump({"atualizado": hoje.isoformat(timespec="minutes"), "conta": conta, "posts_30_dias": posts}, open("dados/posts.json", "w"), ensure_ascii=False, indent=1)
print("ok", conta, len(posts), "posts", len(stories), "stories")
