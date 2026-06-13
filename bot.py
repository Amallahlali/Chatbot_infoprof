# ============================================================
#  bot.py  –  Point d'entrée principal v3.0 (Claude AI)
#
#  Fonctionnalités :
#  ✅ Intégration Claude AI (Anthropic) — questions libres
#  ✅ Historique de conversation par utilisateur
#  ✅ Scheduler : questions à 8h00 + quiz à 18h00
#  ✅ Quiz QCM interactifs
#  ✅ Abonnement / désabonnement
#  ✅ Admin : /stats et /broadcast
# ============================================================

import logging
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

from config import BOT_TOKEN
from handlers.start import start, help_command, categories, subscribe_command, unsubscribe_command
from handlers.faq import button_handler
from handlers.search import search_command
from handlers.quiz import quiz_command
from handlers.admin import stats_command, broadcast_command
from handlers.ai import ai_message_handler, ai_clear_handler, ai_photo_handler
from scheduler import setup_scheduler

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def post_init(app) -> None:
    """Démarre le scheduler après le démarrage de l'application."""
    setup_scheduler(app)


def main() -> None:
    logger.info("🚀 Démarrage Bot Étudiant v3.0 (avec Claude AI)...")

    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .post_init(post_init)        # ✅ Scheduler démarré après event loop
        .build()
    )

    # ── Commandes utilisateur ─────────────────────────────────────────────
    app.add_handler(CommandHandler("start",       start))
    app.add_handler(CommandHandler("help",        help_command))
    app.add_handler(CommandHandler("categories",  categories))
    app.add_handler(CommandHandler("search",      search_command))
    app.add_handler(CommandHandler("quiz",        quiz_command))
    app.add_handler(CommandHandler("subscribe",   subscribe_command))
    app.add_handler(CommandHandler("unsubscribe", unsubscribe_command))
    # ── Commandes admin ───────────────────────────────────────────────────
    app.add_handler(CommandHandler("stats",     stats_command))
    app.add_handler(CommandHandler("broadcast", broadcast_command))

    # ── Boutons inline (FAQ + quiz + AI clear) ────────────────────────────
    app.add_handler(CallbackQueryHandler(ai_clear_handler, pattern="^ai_clear$"))
    app.add_handler(CallbackQueryHandler(button_handler))

    # ── Messages texte libres → Claude AI ────────────────────────────────
    # IMPORTANT: ce handler doit être EN DERNIER
    # ── Photos → Claude Vision AI ─────────────────────────────────
    app.add_handler(MessageHandler(
        filters.PHOTO,
        ai_photo_handler
    ))

    # ── Messages texte libres → Claude AI ─────────────────────────
    # IMPORTANT: ce handler doit être EN DERNIER
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        ai_message_handler
    ))

    logger.info("✅ Bot v3.0 prêt — Claude AI activé !")
    print("\n" + "="*60)
    print("  🎓 BOT APPRENANT INFORMATIQUE v3.0")
    print("  🤖 Claude AI : ACTIVÉ — questions libres acceptées")
    print("  ⏰ Questions: 08:00 | Quiz: 18:00 (Casablanca)")
    print("  ✅ Actif — Ctrl+C pour arrêter")
    print("="*60 + "\n")

    try:
        app.run_polling(
            allowed_updates=["message", "callback_query"],
            drop_pending_updates=True   # ✅ Résout l'erreur Conflict
        )
    except Exception as e:
        logger.error(f"Erreur fatale: {e}")
    

if __name__ == "__main__":
    main()
