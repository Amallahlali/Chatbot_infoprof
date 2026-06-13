# ============================================================
#  scheduler.py  –  Envois quotidiens 8h00 & 18h00
#  Utilise APScheduler AsyncIOScheduler (compatible post_init)
# ============================================================

import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import pytz

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application

from config import (
    MORNING_HOUR, MORNING_MINUTE,
    EVENING_HOUR, EVENING_MINUTE,
    TIMEZONE, ADMIN_ID
)
from subscribers import get_all
from quiz_data import MORNING_QUESTIONS, EVENING_QUIZZES

logger = logging.getLogger(__name__)

# Indices pour rotation
_morning_index = 0
_evening_index = 0


def _next_morning_question():
    global _morning_index
    q = MORNING_QUESTIONS[_morning_index % len(MORNING_QUESTIONS)]
    _morning_index += 1
    return q


def _next_evening_quiz():
    global _evening_index
    q = EVENING_QUIZZES[_evening_index % len(EVENING_QUIZZES)]
    _evening_index += 1
    return q


async def send_morning_question(app: Application) -> None:
    """Envoie la question du matin à tous les abonnés."""
    question = _next_morning_question()
    subscribers = get_all()

    if not subscribers:
        logger.info("Aucun abonné pour la question du matin.")
        return

    keyboard = [
        [InlineKeyboardButton("👁️ Voir la réponse", callback_data=f"morning_ans_{question['id']}")],
        [InlineKeyboardButton("📚 Voir plus de questions", callback_data="main_menu")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    header = (
        f"🌅 *Bonjour ! Question du matin — {question['category']}*\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{question['question']}"
    )

    sent = 0
    failed = 0
    for user_id in subscribers:
        try:
            await app.bot.send_message(
                chat_id=user_id,
                text=header,
                reply_markup=reply_markup,
                parse_mode="Markdown"
            )
            sent += 1
        except Exception as e:
            logger.warning(f"Impossible d'envoyer à {user_id}: {e}")
            failed += 1

    logger.info(f"Question du matin envoyée : {sent} succès, {failed} échecs")
async def send_evening_quiz(app: Application) -> None:
    """Envoie le quiz du soir à tous les abonnés."""
    quiz = _next_evening_quiz()
    subscribers = get_all()

    if not subscribers:
        logger.info("Aucun abonné pour le quiz du soir.")
        return

    option_labels = ["🅐", "🅑", "🅒", "🅓"]
    keyboard = []
    for i, option in enumerate(quiz["options"]):
        keyboard.append([InlineKeyboardButton(
            f"{option_labels[i]} {option}",
            callback_data=f"qans|{quiz['id']}|{i}"
        )])
    keyboard.append([InlineKeyboardButton("📚 Voir plus de quiz", callback_data="quiz_menu")])
    reply_markup = InlineKeyboardMarkup(keyboard)

    message = (
        f"🌆 *Quiz du soir — {quiz['category']}*\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{quiz['question']}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"Choisis ta réponse 👇"
    )

    sent = 0
    failed = 0
    for user_id in subscribers:
        try:
            await app.bot.send_message(
                chat_id=user_id,
                text=message,
                reply_markup=reply_markup,
                parse_mode="Markdown"
            )
            sent += 1
        except Exception as e:
            logger.warning(f"Impossible d'envoyer à {user_id}: {e}")
            failed += 1

    logger.info(f"Quiz du soir envoyé : {sent} succès, {failed} échecs")
def setup_scheduler(app: Application) -> AsyncIOScheduler:
    """Configure et démarre le scheduler — à appeler depuis post_init."""
    tz = pytz.timezone(TIMEZONE)
    scheduler = AsyncIOScheduler(timezone=tz)

    # ── 8h00 — Question du matin ────────────────────────────────────────
    scheduler.add_job(
        send_morning_question,
        trigger=CronTrigger(hour=MORNING_HOUR, minute=MORNING_MINUTE, timezone=tz),
        args=[app],
        id="morning_question",
        name="Question du matin",
        replace_existing=True
    )

    # ── 18h00 — Quiz du soir ────────────────────────────────────────────
    scheduler.add_job(
        send_evening_quiz,
        trigger=CronTrigger(hour=EVENING_HOUR, minute=EVENING_MINUTE, timezone=tz),
        args=[app],
        id="evening_quiz",
        name="Quiz du soir",
        replace_existing=True
    )

    scheduler.start()
    logger.info(
        f"⏰ Scheduler démarré — "
        f"Matin: {MORNING_HOUR:02d}:{MORNING_MINUTE:02d} | "
        f"Soir: {EVENING_HOUR:02d}:{EVENING_MINUTE:02d} "
        f"({TIMEZONE})"
    )
    return scheduler
