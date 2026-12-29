"""Só leitura: confere se a chave do repositório enxerga o Instagram da P&B Sistemas. Não publica nada."""
import json, os, urllib.parse, urllib.request
IG_ID = "17841439005034898"   # P&B Sistemas
API = "https://graph.facebook.com/v23.0"
res = {}
try:
    q = urllib.parse.urlencode({"fields": "username,followers_count,media_count", "access_token": os.environ["IG_TOKEN"]})
    with urllib.request.urlopen(f"{API}/{IG_ID}?{q}", timeout=60) as r:
        res["conta"] = json.load(r)
except urllib.error.HTTPError as e:
    res["erro"] = e.read().decode()[:400]
except Exception as e:
    res["erro"] = str(e)[:400]
json.dump(res, open("pb/validacao.json", "w"), ensure_ascii=False, indent=1)
print(res)
