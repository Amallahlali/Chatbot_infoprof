# ============================================================
#  handlers/start.py  –  /start, /help, /categories, /subscribe
#  v3.0 : mention de l'IA dans le menu et l'aide
# ============================================================

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from faq_data import FAQ
import subscribers as sub_manager


def build_main_keyboard():
    keyboard = [
        [InlineKeyboardButton("🎯 Quiz Interactif", callback_data="quiz_menu")],
        [InlineKeyboardButton("🔍 Rechercher", callback_data="search_hint")],
        [InlineKeyboardButton("🔔 S'abonner aux notifications", callback_data="subscribe")],
        [InlineKeyboardButton("ℹ️ Aide", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    first_name = user.first_name if user.first_name else "Apprenant"
    is_sub = sub_manager.is_subscribed(user.id)
    sub_status = "✅ Abonné aux notifications" if is_sub else "🔔 Non abonné"

    welcome_text = (
        f"السلام عليكم {first_name}! 👋\n\n"
        "🎓 *Bot apprenant -TC Lycée v3.0*\n\n"
        "📌 *Ce que je peux faire :*\n"
        "• 🤖 Répondre à *toutes tes questions* en temps réel (IA)\n"
        "• 📚 Navigation par matière avec réponses instantanées\n"
        "• 🎯 Quiz interactifs avec correction et explication\n"
        "• 🔍 Recherche dans toute la base de données\n"
        "• ⏰ Question chaque matin à *8h00*\n"
        "• 🌆 Quiz chaque soir à *18h00*\n\n"
        "💡 *Astuce :* Écris directement ta question en français ou en darija "
        "et je te réponds grâce à l'intelligence artificielle !\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"Statut : {sub_status}\n"
        "━━━━━━━━━━━━━━━━━━━━━"
    )

    await update.message.reply_text(
        welcome_text,
        reply_markup=build_main_keyboard(),
        parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    help_text = (
        "📋 *Commandes disponibles :*\n\n"
        "• /start — Menu principal 🏠\n"
        "• /help — Cette aide ℹ️\n"
        "• /search `<mot>` — Chercher une question 🔍\n"
        "• /categories — Voir toutes les matières 📚\n"
        "• /quiz — Quiz interactif aléatoire 🎯\n"
        "• /subscribe — S'abonner aux notifications 🔔\n"
        "• /unsubscribe — Se désabonner 🔕\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "🤖 *Intelligence Artificielle :*\n"
        "Écris n'importe quelle question directement dans le chat "
        "et Claude AI te répondra instantanément !\n\n"
        "*Exemples :*\n"
        "• « C'est quoi un algorithme ? »\n"
        "• « Explique-moi les instructions officiels »\n"
        "• « C' ? »\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "⏰ *Notifications automatiques :*\n"
        "• 🌅 8h00 — Question du jour\n"
        "• 🌆 18h00 — Quiz du soir\n\n"
        "💡 *Astuce :* `/search pointeur` pour chercher dans la FAQ !"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")


async def categories(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = []
    for key, data in FAQ.items():
        keyboard.append([InlineKeyboardButton(data["label"], callback_data=f"cat_{key}")])
    keyboard.append([InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")])
    await update.message.reply_text(
        "📚 *Toutes les matières disponibles :*",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


async def subscribe_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    is_new = sub_manager.subscribe(user_id)
    if is_new:
        await update.message.reply_text(
            "✅ *Abonnement activé !*\n\n"
            "Tu recevras chaque jour :\n"
            "🌅 *8h00* — Question du jour\n"
            "🌆 *18h00* — Quiz interactif\n\n"
            "Pour te désabonner : /unsubscribe",
            parse_mode="Markdown"
        )
    else:
        await update.message.reply_text(
            "ℹ️ Tu es déjà abonné !\n\nPour te désabonner : /unsubscribe"
        )


async def unsubscribe_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    removed = sub_manager.unsubscribe(user_id)
    if removed:
        await update.message.reply_text(
            "🔕 *Désabonnement effectué.*\n\n"
            "Tu ne recevras plus les notifications quotidiennes.\n"
            "Pour te réabonner : /subscribe",
            parse_mode="Markdown"
        )
    else:
        await update.message.reply_text(
            "ℹ️ Tu n'étais pas abonné.\n\nPour t'abonner : /subscribe"
        )
