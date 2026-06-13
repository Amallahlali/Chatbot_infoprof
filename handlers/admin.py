# ============================================================
#  handlers/admin.py  –  Commandes admin (/stats, /broadcast)
#  v3.0 : inclut les stats AI
# ============================================================

from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_ID
import subscribers as sub_manager
from handlers.ai import get_conversation_count


def _is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not _is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ Accès refusé.")
        return

    count = sub_manager.count()
    ai_active = get_conversation_count()

    await update.message.reply_text(
        f"📊 *Statistiques du Bot v3.0*\n\n"
        f"👥 *Abonnés notifications :* {count}\n"
        f"🤖 *Sessions AI actives :* {ai_active}\n\n"
        f"⏰ Prochain envoi :\n"
        f"🌅 8h00 — Question du matin\n"
        f"🌆 18h00 — Quiz du soir",
        parse_mode="Markdown"
    )


async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not _is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ Accès refusé.")
        return

    if not context.args:
        await update.message.reply_text(
            "📢 *Utilisation :* `/broadcast <message>`\n\n"
            "Exemple : `/broadcast Rappel : examen demain à 9h00 !`",
            parse_mode="Markdown"
        )
        return

    message = " ".join(context.args)
    subscribers = sub_manager.get_all()

    if not subscribers:
        await update.message.reply_text("Aucun abonné.")
        return

    sent = 0
    failed = 0
    for user_id in subscribers:
        try:
            await context.bot.send_message(
                chat_id=user_id,
                text=f"📢 *Message de l'admin :*\n\n{message}",
                parse_mode="Markdown"
            )
            sent += 1
        except Exception:
            failed += 1

    await update.message.reply_text(
        f"✅ Broadcast terminé !\n"
        f"Envoyé à {sent} / {sent + failed} abonnés."
    )
