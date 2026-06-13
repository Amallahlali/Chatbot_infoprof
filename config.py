# ============================================================
#  config.py  –  Configuration centrale du bot v3.0 (Claude AI)
# ============================================================
#
#  ⚠️ IMPORTANT : aucune clé secrète n'est écrite ici.
#  Les secrets (token Telegram + clé Anthropic) sont lus depuis
#  le fichier .env, qui n'est JAMAIS envoyé sur GitHub.
# ============================================================

import os
from dotenv import load_dotenv

# Charge automatiquement les variables du fichier .env (en local)
load_dotenv()

# 🔑 Token BotFather Telegram  — défini dans .env
BOT_TOKEN = os.getenv("BOT_TOKEN")

# 🤖 Clé API Claude (Anthropic) — définie dans .env
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")

# Sécurité : on arrête le bot tout de suite si un secret manque,
# avec un message clair au lieu d'une erreur incompréhensible plus loin.
if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN manquant. Copie le fichier .env.example vers .env "
        "et mets-y ton token Telegram (obtenu via @BotFather)."
    )
if not CLAUDE_API_KEY:
    raise RuntimeError(
        "CLAUDE_API_KEY manquante. Ajoute-la dans ton fichier .env "
        "(clé obtenue sur console.anthropic.com)."
    )

# Modèle Claude à utiliser
CLAUDE_MODEL = "claude-sonnet-4-5"

# Nom du bot
BOT_NAME = "bot_info_lycee"

# Ton Telegram ID admin — lu depuis .env (avec valeur par défaut)
ADMIN_ID = int(os.getenv("ADMIN_ID", "1830834692"))

# ── Scheduler ────────────────────────────────────────────────────────────────
MORNING_HOUR   = 8
MORNING_MINUTE = 0
EVENING_HOUR   = 23
EVENING_MINUTE = 0
TIMEZONE = "Africa/Casablanca"

# ── Persistance abonnés ──────────────────────────────────────────────────────
SUBSCRIBERS_FILE = "subscribers.json"