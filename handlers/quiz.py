# ============================================================
#  handlers/quiz.py  –  Commande /quiz
# ============================================================

import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from quiz_data import EVENING_QUIZZES


async def quiz_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Commande /quiz — envoie un quiz aléatoire immédiatement."""
    quiz = random.choice(EVENING_QUIZZES)

    option_labels = ["🅐", "🅑", "🅒", "🅓"]
    keyboard = []
    for i, option in enumerate(quiz["options"]):
        keyboard.append([InlineKeyboardButton(
            f"{option_labels[i]} {option}",
            callback_data=f"qans|{quiz['id']}|{i}"
        )])
    keyboard.append([InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")])

    await update.message.reply_text(
        f"🎯 *Quiz — {quiz['category']}*\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{quiz['question']}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"Choisis ta réponse 👇",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )
