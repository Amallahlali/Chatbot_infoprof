# ============================================================
#  handlers/faq.py  –  Navigation FAQ + Quiz interactifs
# ============================================================

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from faq_data import FAQ
from quiz_data import EVENING_QUIZZES, MORNING_QUESTIONS
import subscribers as sub_manager
import random
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from logger_data import log_quiz_answer


# ── Keyboards ────────────────────────────────────────────────────────────────

def build_main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🎯 Quiz Interactif", callback_data="quiz_menu")],
        [InlineKeyboardButton("🔍 Rechercher", callback_data="search_hint")],
        [InlineKeyboardButton("🔔 S'abonner aux notifications", callback_data="subscribe")],
        [InlineKeyboardButton("ℹ️ Aide", callback_data="aide_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def build_questions_keyboard(cat_key: str):
    cat = FAQ.get(cat_key)
    if not cat:
        return None
    keyboard = []
    for item in cat["questions"]:
        short_q = item["q"][:45] + "…" if len(item["q"]) > 45 else item["q"]
        keyboard.append([InlineKeyboardButton(f"❓ {short_q}", callback_data=f"q_{item['id']}")])
    keyboard.append([InlineKeyboardButton("◀️ Retour aux matières", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


def build_quiz_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🎲 Quiz aléatoire", callback_data="quiz_random")],
    ]
    # Un bouton par catégorie — slug = dernier mot de la catégorie en minuscules
    seen = {}
    for quiz in EVENING_QUIZZES:
        cat = quiz["category"]
        if cat not in seen:
            slug = cat.split()[-1].lower()
            seen[cat] = slug
            keyboard.append([InlineKeyboardButton(
                f"Quiz — {cat}",
                callback_data=f"quizcat_{slug}"
            )])
    keyboard.append([InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


def build_quiz_keyboard(quiz_id: str, options: list):
    """Boutons de réponse pour un quiz. callback = qans|{quiz_id}|{index}"""
    option_labels = ["🅐", "🅑", "🅒", "🅓"]
    keyboard = []
    for i, option in enumerate(options):
        keyboard.append([InlineKeyboardButton(
            f"{option_labels[i]} {option}",
            callback_data=f"qans|{quiz_id}|{i}"
        )])
    keyboard.append([InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


# ── Helpers ───────────────────────────────────────────────────────────────────

def _find_quiz(quiz_id: str):
    for q in EVENING_QUIZZES:
        if q["id"] == quiz_id:
            return q
    return None


def _find_morning(q_id: str):
    for q in MORNING_QUESTIONS:
        if q["id"] == q_id:
            return q
    return None


def _send_quiz(quiz: dict):
    """Retourne le texte + keyboard d'un quiz."""
    text = (
        f"🎯 *Quiz — {quiz['category']}*\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{quiz['question']}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"Choisis ta réponse 👇"
    )
    return text, build_quiz_keyboard(quiz["id"], quiz["options"])


# ── Handler principal ─────────────────────────────────────────────────────────

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data

    # ── Menu principal ────────────────────────────────────────────────────
    if data == "main_menu":
        await query.edit_message_text(
            "🏠 *Menu Principal*\n\nChoisissez une matière ou une action :",
            reply_markup=build_main_menu_keyboard(),
            parse_mode="Markdown"
        )

    # ── Catégorie ─────────────────────────────────────────────────────────
    elif data.startswith("cat_"):
        cat_key = data[4:]
        cat = FAQ.get(cat_key)
        if cat:
            count = len(cat["questions"])
            await query.edit_message_text(
                f"{cat['label']}\n\n"
                f"📌 *{count} questions disponibles* — Choisis ta question :",
                reply_markup=build_questions_keyboard(cat_key),
                parse_mode="Markdown"
            )

    # ── Question FAQ ──────────────────────────────────────────────────────
    elif data.startswith("q_"):
        q_id = data[2:]
        found = None
        parent_cat = None
        for cat_key, cat_data in FAQ.items():
            for item in cat_data["questions"]:
                if item["id"] == q_id:
                    found = item
                    parent_cat = cat_key
                    break
            if found:
                break

        if found:
            keyboard = [
                [InlineKeyboardButton("◀️ Autres questions", callback_data=f"cat_{parent_cat}")],
                [InlineKeyboardButton("🎯 Tester avec un quiz", callback_data="quiz_random")],
                [InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")],
            ]
            await query.edit_message_text(
                found["a"],
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode="Markdown"
            )
        else:
            await query.edit_message_text("❌ Question introuvable.")

    # ── Quiz menu ─────────────────────────────────────────────────────────
    elif data == "quiz_menu":
        await query.edit_message_text(
            "🎯 *Quiz Interactifs*\n\n"
            "Teste tes connaissances avec nos QCM !\n"
            "━━━━━━━━━━━━━━━━━━━━━",
            reply_markup=build_quiz_menu_keyboard(),
            parse_mode="Markdown"
        )

    # ── Quiz par catégorie ────────────────────────────────────────────────
    elif data.startswith("quizcat_"):
        slug = data[len("quizcat_"):]
        matching = [q for q in EVENING_QUIZZES if q["category"].split()[-1].lower() == slug]
        if not matching:
            matching = EVENING_QUIZZES
        quiz = random.choice(matching)
        text, kb = _send_quiz(quiz)
        await query.edit_message_text(text, reply_markup=kb, parse_mode="Markdown")

    # ── Quiz aléatoire ────────────────────────────────────────────────────
    elif data == "quiz_random":
        quiz = random.choice(EVENING_QUIZZES)
        text, kb = _send_quiz(quiz)
        await query.edit_message_text(text, reply_markup=kb, parse_mode="Markdown")

    # ── Réponse quiz  (format: qans|eq_1|2) ──────────────────────────────
    elif data.startswith("qans|"):
        _, quiz_id, idx_str = data.split("|")
        answer_idx = int(idx_str)
        quiz = _find_quiz(quiz_id)

        if not quiz:
            await query.edit_message_text("❌ Quiz introuvable.")
            return

        is_correct = (answer_idx == quiz["correct"])
        selected = quiz["options"][answer_idx]
        correct  = quiz["options"][quiz["correct"]]

        # ── Sauvegarder dans le log ──────────────────────────────────────
        try:
            log_quiz_answer(
                user_id=query.from_user.id,
                user_name=query.from_user.first_name or str(query.from_user.id),
                quiz_id=quiz_id,
                question=quiz["question"],
                category=quiz["category"],
                selected_option=selected,
                correct_option=correct,
                is_correct=is_correct
            )
        except Exception:
            pass

        if is_correct:
            header = "✅ *Bonne réponse ! Bravo !* 🎉\n\n"
        else:
            header = (
                f"❌ *Mauvaise réponse.*\n"
                f"Ta réponse : *{selected}*\n"
                f"Bonne réponse : *{correct}*\n\n"
            )

        keyboard = [
            [InlineKeyboardButton("🔄 Autre quiz", callback_data="quiz_random")],
            [InlineKeyboardButton("📚 Choisir catégorie", callback_data="quiz_menu")],
            [InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")],
        ]
        await query.edit_message_text(
            header + quiz["explanation"],
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # ── Réponse question du matin ─────────────────────────────────────────
    elif data.startswith("morning_ans_"):
        q_id = data[len("morning_ans_"):]
        question = _find_morning(q_id)

        if not question:
            await query.edit_message_text("❌ Question introuvable.")
            return

        keyboard = [
            [InlineKeyboardButton("🎯 Faire un quiz", callback_data="quiz_random")],
            [InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")],
        ]
        await query.edit_message_text(
            f"💡 *{question['title']}*\n\n{question['answer']}",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # ── Subscribe inline ──────────────────────────────────────────────────
    elif data == "subscribe":
        user_id = query.from_user.id
        is_new = sub_manager.subscribe(user_id)
        keyboard = [[InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")]]
        if is_new:
            await query.edit_message_text(
                "✅ *Abonnement activé !*\n\n"
                "Tu recevras chaque jour :\n"
                "🌅 *8h00* — Question du jour\n"
                "🌆 *18h00* — Quiz interactif\n\n"
                "Pour te désabonner : /unsubscribe",
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode="Markdown"
            )
        else:
            await query.edit_message_text(
                "ℹ️ *Tu es déjà abonné !*\n\nPour te désabonner : /unsubscribe",
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode="Markdown"
            )


    # ── Aide inline ───────────────────────────────────────────────────────
    elif data == "help":
        keyboard = [[InlineKeyboardButton("◀️ Retour", callback_data="main_menu")]]
        await query.edit_message_text(
            "ℹ️ *Aide*\n\n"
            "• Clique sur une matière pour voir les questions\n"
            "• 🎯 *Quiz* pour tester tes connaissances\n"
            "• Utilise `/search mot` pour chercher\n"
            "• `/subscribe` pour les notifications quotidiennes\n\n"
            "⏰ *Envois automatiques :*\n"
            "🌅 8h00 — Question du jour\n"
            "🌆 18h00 — Quiz du soir\n\n"
            "🇲🇦 *Bot fait pour les étudiants en informatique !*",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )
