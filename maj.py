# Met à jour abonnes.json : total des abonnés TikTok + Instagram + YouTube + Page Facebook (via Upload-Post).
# Si un réseau ne répond pas, on garde son dernier chiffre connu.
import json, os, sys, urllib.request, datetime
KEY = os.environ.get("UPLOADPOST_API_KEY", "")
if not KEY: sys.exit("Clé UPLOADPOST_API_KEY manquante (Settings > Secrets > Actions)")
RESEAUX = ["tiktok", "instagram", "youtube", "facebook"]
try:
    ancien = json.load(open("abonnes.json", encoding="utf-8"))
except Exception:
    ancien = {"reseaux": {}}
valeurs = {r: int(ancien.get("reseaux", {}).get(r, 0) or 0) for r in RESEAUX}
url = ("https://api.upload-post.com/api/analytics/default?platforms=" + ",".join(RESEAUX)
       + "&page_id=1241688589038236")
req = urllib.request.Request(url, headers={"Authorization": "Apikey " + KEY, "Accept": "application/json"})
with urllib.request.urlopen(req, timeout=90) as r:
    data = json.load(r)
journal = []
for r in RESEAUX:
    n = (data.get(r) or {}).get("followers")
    if isinstance(n, (int, float)) and n > 0:
        valeurs[r] = int(n); journal.append(f"{r}={int(n)}")
    else:
        journal.append(f"{r}=inchangé")
total = sum(valeurs.values())
if total <= 0: sys.exit("Aucun chiffre valable, ancien total conservé")
out = {"total": total, "reseaux": valeurs,
       "maj": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()}
json.dump(out, open("abonnes.json", "w", encoding="utf-8"), indent=2)
print("OK total", total, ", ".join(journal))
