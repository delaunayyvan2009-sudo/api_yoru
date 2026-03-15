from fastapi import FastAPI
from pydantic import BaseModel
import requests
from datetime import datetime

app = FastAPI()

DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1481023394731261952/bEkVuUviJMA-t6ykxLh596IR0tAKsDhRRLf9FmoTuthwDPjYGXRZM0kU5S7W_DWA5K9i"

class Candidature(BaseModel):
    pseudo_rl: str
    pseudo_discord: str
    age: int
    rank: str
    tracker: str
    disponibilites: str
    autre_team: bool
    tournois: bool
    motivation: str
    accepte_regles: bool

@app.post("/candidature")
def envoyer_candidature(data: Candidature):
    autre_team = "✅ Oui" if data.autre_team else "❌ Non"
    tournois = "🏆 Oui" if data.tournois else "❌ Non"
    regles = "✅ Oui" if data.accepte_regles else "❌ Non"

    embed = {
        "title": "📥 Nouvelle Candidature — Team YŌRU",
        "description": "Une nouvelle candidature vient d'être envoyée depuis le site.",
        "color": 65535,
        "fields": [
            {"name": "🎮 Informations Joueur", "value": f"**Pseudo RL :** `{data.pseudo_rl}`\n**Discord :** `{data.pseudo_discord}`\n**Âge :** `{data.age}`\n**Rank 3s :** `{data.rank}`", "inline": False},
            {"name": "📊 Profil", "value": f"🔗 **Tracker :** {data.tracker}", "inline": False},
            {"name": "🕒 Disponibilités", "value": data.disponibilites, "inline": False},
            {"name": "📌 Expérience", "value": f"👥 **Déjà dans une team :** {autre_team}\n🏆 **Tournois déjà faits :** {tournois}", "inline": False},
            {"name": "💬 Motivation", "value": data.motivation, "inline": False},
            {"name": "📜 Respect des règles", "value": regles, "inline": False}
        ],
        "footer": {"text": "Système de candidature YŌRU"},
        "timestamp": datetime.utcnow().isoformat()
    }

    payload = {"username": "YŌRU Candidatures", "embeds": [embed]}
    requests.post(DISCORD_WEBHOOK_URL, json=payload)

    return {"status": "ok", "message": "Candidature envoyée avec succès"}