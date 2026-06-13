# ============================================================
#  handlers/ai.py  –  Intégration Claude AI (Anthropic)
#  Modèle : claude-sonnet-4-20250514
#  Inscription : console.anthropic.com
# ============================================================

import logging
import re
import anthropic
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import CLAUDE_API_KEY, CLAUDE_MODEL
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from logger_data import log_conversation

logger = logging.getLogger(__name__)

# ── Client Claude ─────────────────────────────────────────────────────────────
claude_client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

# ── Historique par utilisateur ────────────────────────────────────────────────
_conversations: dict[int, list[dict]] = {}
_exercise_mode: dict[int, bool] = {}   # True si on est en mode guidage exercice
MAX_HISTORY = 8

# ── Mots-clés détection demande de correction ─────────────────────────────────
CORRECTION_KEYWORDS = [
    "correction", "corriger", "corrige", "la réponse", "donne moi la réponse",
    "donne la réponse", "résoudre", "résous", "résous moi", "fais l'exercice",
    "fais moi", "la solution", "donne la solution", "résolution",
    "répondre à", "réponse de", "résultat de", "calculer", "calcule",
    # Darija / frandarija
    "correction dyalt", "3tini correction", "3tini la réponse",
    "correction dyal", "wakha correction", "correction safi",
    "3tini l résultat", "bghit correction", "bghit la solution",
    "donne moi", "solve", "answer", "solved",
    # Variantes françaises courantes
    "je veux la correction", "envoie la correction", "donne moi la correction",
    "c'est quoi la réponse", "quelle est la réponse", "quel est le résultat",
]

def _is_correction_request(text: str) -> bool:
    """Détecte si le message est une demande de correction d'exercice."""
    text_lower = text.lower().strip()
    for kw in CORRECTION_KEYWORDS:
        if kw in text_lower:
            return True
    return False

# ── System prompt de base ─────────────────────────────────────────────────────
SYSTEM_PROMPT = """Tu es un assistant pédagogique intelligent spécialisé en informatique, conçu pour aider les apprenants marocains du Tronc Commun en informatique.

Ton rôle :
- Répondre aux questions d'informatique de manière claire, précise et pédagogique selon les instructions officielles du ministère de l'éducation nationale marocaine
- Adapter ton niveau de langage à des apprenants de 15-17 ans
- Niveau : tronc commun au lycée marocain
- Utiliser un mélange naturel de français et de darija marocaine pour rendre les explications accessibles
- Donner des exemples concrets, simples et du code commenté quand c'est utile
- Encourager l'apprenant et stimuler sa curiosité

Matières couvertes : Algorithmique, Pascal, Réseaux, Systèmes d'exploitation, Mathématiques.

Règles importantes :
- Réponds TOUJOURS en français (tu peux ajouter des mots en darija pour illustrer)
- Si la question n'est pas liée à l'informatique, redirige poliment
- Utilise du code formaté avec ``` quand tu donnes des exemples
- Sois encourageant : "Bonne question!", "Mezyan!", "Continue comme ça!"
- Pour les concepts complexes, divise en étapes simples numérotées
- Réponds de manière concise (maximum 300 mots)"""

# ── System prompt mode guidage exercice ──────────────────────────────────────
EXERCISE_GUIDE_PROMPT = """Tu es un professeur particulier bienveillant qui aide un apprenant marocain du Tronc Commun en informatique.

RÈGLE ABSOLUE : Tu ne dois JAMAIS donner la correction ou la solution directe d'un exercice.

Ta méthode de travail (méthode socratique) :
1. Commence par dire à l'apprenant que tu ne peux pas lui donner la correction directement
2. Explique l'exercice simplement avec tes propres mots
3. Pose UNE SEULE question à l'apprenant pour commencer (la première étape)
4. Attends sa réponse avant de continuer
5. Si sa réponse est correcte → félicite-le et passe à l'étape suivante
6. Si sa réponse est incorrecte → donne un indice sans donner la réponse, et repose la question
7. Continue étape par étape jusqu'à ce que l'apprenant trouve la solution par lui-même
8. À la fin, félicite-le chaleureusement pour son travail

Ton style :
- Langage simple, adapté à 15-17 ans
- Utilise la darija marocaine pour encourager : "Mezyan!", "Wach fhmti?", "Continue!", "3aychek!"
- Sois patient et positif à chaque étape
- Maximum 150 mots par réponse
- Pose toujours UNE SEULE question à la fois (jamais plusieurs)
- Termine TOUJOURS ta réponse par une question ou une invitation à essayer

Matières couvertes : Algorithmique, Pascal, Réseaux, Systèmes d'exploitation, Mathématiques."""


# ── Message de refus de correction ───────────────────────────────────────────
def _get_refusal_message() -> str:
    return (
        "📚 *Je ne peux pas te donner la correction directement !*\n\n"
        "Mais ne t'inquiète pas — je vais t'aider à la trouver toi-même, "
        "étape par étape, comme un prof à la maison 🏠\n\n"
        "Envoie-moi l'énoncé de ton exercice et on commence ensemble ! 💪"
    )


# ── Appel à l'API Claude ──────────────────────────────────────────────────────
def _call_claude(messages: list[dict], system: str = SYSTEM_PROMPT) -> str:
    """Envoie les messages à Claude AI et retourne la réponse."""
    response = claude_client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        system=system,
        messages=messages
    )
    return response.content[0].text


# ── Handler principal ─────────────────────────────────────────────────────────
async def ai_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Intercepte tout message texte libre et répond via Claude AI."""
    user = update.effective_user
    user_id = user.id
    user_text = update.message.text.strip()

    if len(user_text) < 2:
        return

    await update.message.chat.send_action("typing")

    if user_id not in _conversations:
        _conversations[user_id] = []
    if user_id not in _exercise_mode:
        _exercise_mode[user_id] = False

    # ── Détection demande de correction ──────────────────────────────────────
    if _is_correction_request(user_text):
        _exercise_mode[user_id] = True
        _conversations[user_id] = []   # Reset historique pour nouveau contexte

        keyboard = [[
            InlineKeyboardButton("📝 Envoyer mon exercice", callback_data="ai_clear"),
            InlineKeyboardButton("🏠 Menu", callback_data="main_menu"),
        ]]
        await update.message.reply_text(
            _get_refusal_message(),
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    # ── Choix du system prompt selon le mode ─────────────────────────────────
    system = EXERCISE_GUIDE_PROMPT if _exercise_mode[user_id] else SYSTEM_PROMPT

    # Ajouter le message de l'utilisateur
    _conversations[user_id].append({"role": "user", "content": user_text})

    # Limiter l'historique
    if len(_conversations[user_id]) > MAX_HISTORY * 2:
        _conversations[user_id] = _conversations[user_id][-MAX_HISTORY * 2:]

    try:
        reply = _call_claude(_conversations[user_id], system=system)

        # Ajouter la réponse à l'historique
        _conversations[user_id].append({"role": "assistant", "content": reply})

        # Détecter si l'exercice est résolu (Claude félicite = fin de session)
        end_keywords = ["bravo", "félicitations", "excellent", "parfait", "tu as réussi",
                        "c'est correct", "très bien", "mezyan bzzaf", "wlidiii"]
        if _exercise_mode[user_id] and any(kw in reply.lower() for kw in end_keywords):
            _exercise_mode[user_id] = False

        # ── Sauvegarder dans le log ──────────────────────────────────────────
        try:
            log_conversation(
                user_id=user_id,
                user_name=user.first_name or str(user_id),
                question=user_text,
                answer=reply
            )
        except Exception:
            pass

        # Boutons adaptés selon le mode
        if _exercise_mode[user_id]:
            keyboard = [[
                InlineKeyboardButton("❌ Abandonner l'exercice", callback_data="ai_clear"),
                InlineKeyboardButton("🏠 Menu", callback_data="main_menu"),
            ]]
        else:
            keyboard = [[
                InlineKeyboardButton("🔄 Nouvelle question", callback_data="ai_clear"),
                InlineKeyboardButton("🏠 Menu", callback_data="main_menu"),
            ]]

        # Découper si > 4000 chars (limite Telegram)
        if len(reply) > 4000:
            chunks = [reply[i:i+4000] for i in range(0, len(reply), 4000)]
            for i, chunk in enumerate(chunks):
                if i == len(chunks) - 1:
                    await update.message.reply_text(
                        chunk,
                        parse_mode="Markdown",
                        reply_markup=InlineKeyboardMarkup(keyboard)
                    )
                else:
                    await update.message.reply_text(chunk, parse_mode="Markdown")
        else:
            try:
                await update.message.reply_text(
                    reply,
                    parse_mode="Markdown",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
            except Exception:
                await update.message.reply_text(
                    reply,
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )

        logger.info(f"Claude AI répondu à {user.first_name} ({user_id}) "
                    f"[mode={'exercice' if _exercise_mode.get(user_id) else 'normal'}]: "
                    f"{user_text[:50]}...")

    except anthropic.AuthenticationError:
        logger.error("Erreur authentification Claude API — clé invalide")
        await update.message.reply_text(
            "⚠️ *Erreur de configuration*\n\n"
            "La clé CLAUDE\\_API\\_KEY n'est pas valide.\n"
            "Vérifie `config.py` — obtiens ta clé sur console.anthropic.com",
            parse_mode="Markdown"
        )

    except anthropic.RateLimitError:
        await update.message.reply_text(
            "⏳ *Trop de requêtes !*\n\n"
            "Attends quelques secondes et réessaie 😊",
            parse_mode="Markdown"
        )

    except anthropic.APIError as e:
        logger.error(f"Erreur API Claude: {e}")
        await update.message.reply_text(
            "😕 Service indisponible. Réessaie dans un instant ou utilise /search."
        )

    except Exception as e:
        logger.error(f"Erreur inattendue AI: {e}")
        await update.message.reply_text(
            "😕 Une erreur s'est produite. Réessaie dans quelques instants."
        )


# ── Handler reset ─────────────────────────────────────────────────────────────
async def ai_clear_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Réinitialise l'historique et quitte le mode exercice."""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    _conversations[user_id] = []
    _exercise_mode[user_id] = False

    await query.edit_message_text(
        "🔄 *Conversation réinitialisée !*\n\n"
        "Pose ta nouvelle question directement 👇",
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")
        ]]),
        parse_mode="Markdown"
    )


def get_conversation_count() -> int:
    return len([uid for uid, hist in _conversations.items() if hist])


# ── Handler pour les images ───────────────────────────────────────────────────
import base64
from telegram import PhotoSize as TGPhoto

def _call_claude_with_image(image_bytes: bytes, caption: str = "") -> str:
    """Envoie une image à Claude Vision API et retourne la réponse pédagogique."""
    image_b64 = base64.standard_b64encode(image_bytes).decode("utf-8")
    is_correction = _is_correction_request(caption)
    system = EXERCISE_GUIDE_PROMPT if is_correction else SYSTEM_PROMPT

    response = claude_client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        system=system,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": image_b64,
                    }
                },
                {
                    "type": "text",
                    "text": caption if caption else "Explique-moi cet exercice étape par étape."
                }
            ]
        }]
    )
    return response.content[0].text


async def ai_photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Intercepte les photos envoyées par l'apprenant et les traite via Claude Vision."""
    user = update.effective_user
    user_id = user.id

    await update.message.chat.send_action("typing")

    # Meilleure qualité de photo disponible
    photo = update.message.photo[-1]
    caption = update.message.caption or ""

    # Si pas de caption → demande de correction par défaut
    if not caption:
        caption = "je veux la correction de cet exercice"

    # Détecter si c'est une demande de correction
    is_correction = _is_correction_request(caption)
    if is_correction:
        _exercise_mode[user_id] = True
        _conversations[user_id] = []

    try:
        # Télécharger la photo
        photo_file = await context.bot.get_file(photo.file_id)
        image_bytes = bytes(await photo_file.download_as_bytearray())

        # Appel Claude Vision
        reply = _call_claude_with_image(image_bytes, caption)

        # ── Sauvegarder le contexte dans l'historique ─────────────────
        # Important : permet à Claude de se souvenir de l'exercice
        # lors des échanges suivants
        if user_id not in _conversations:
            _conversations[user_id] = []
        _conversations[user_id].append({
            "role": "user",
            "content": f"[L'apprenant a envoyé une image de cet exercice] {caption}"
        })
        _conversations[user_id].append({
            "role": "assistant",
            "content": reply
        })

        # Sauvegarder dans le log
        try:
            log_conversation(
                user_id=user_id,
                user_name=user.first_name or str(user_id),
                question=f"[IMAGE] {caption}",
                answer=reply
            )
        except Exception:
            pass

        # Boutons adaptés selon le mode
        if _exercise_mode.get(user_id):
            keyboard = [[
                InlineKeyboardButton("❌ Abandonner l'exercice", callback_data="ai_clear"),
                InlineKeyboardButton("🏠 Menu", callback_data="main_menu"),
            ]]
        else:
            keyboard = [[
                InlineKeyboardButton("🔄 Nouvelle question", callback_data="ai_clear"),
                InlineKeyboardButton("🏠 Menu", callback_data="main_menu"),
            ]]

        try:
            await update.message.reply_text(
                reply,
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
        except Exception:
            await update.message.reply_text(
                reply,
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        logger.info(f"Claude Vision répondu à {user.first_name} ({user_id}) "
                    f"[mode={'exercice' if _exercise_mode.get(user_id) else 'normal'}]")

    except Exception as e:
        logger.error(f"Erreur traitement image: {e}")
        await update.message.reply_text(
            "😕 Je n'ai pas pu lire l'image correctement.\n"
            "Essaie de me décrire l'exercice en texte 📝"
        )
