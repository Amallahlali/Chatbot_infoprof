# ============================================================
#  handlers/search.py  –  Recherche dans les Q&A
# ============================================================

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from faq_data import ALL_QA


def search_faq(query: str, max_results: int = 5):
    """Recherche simple par mots-clés dans questions et réponses."""
    query_lower = query.lower().strip()
    keywords = query_lower.split()
    results = []

    for item in ALL_QA:
        score = 0
        search_text = (item["q"] + " " + item["a"]).lower()
        for kw in keywords:
            if kw in search_text:
                score += search_text.count(kw)
        if score > 0:
            results.append((score, item))

    # Trier par score décroissant
    results.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in results[:max_results]]


async def search_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Commande /search <mot-clé>."""
    if not context.args:
        await update.message.reply_text(
            "🔍 *Utilisation :* `/search <mot-clé>`\n\n"
            "📌 *Exemples :*\n"
            "• `/search pointeur`\n"
            "• `/search complexité O(n)`\n"
            "• `/search TCP UDP`\n"
            "• `/search JOIN SQL`",
            parse_mode="Markdown"
        )
        return

    query = " ".join(context.args)
    results = search_faq(query)

    if not results:
        await update.message.reply_text(
            f"😕 Aucun résultat pour *\"{query}\"*\n\n"
            "💡 Essaie avec d'autres mots-clés ou utilise /categories",
            parse_mode="Markdown"
        )
        return

    keyboard = []
    for item in results:
        short_q = item["q"][:50] + "…" if len(item["q"]) > 50 else item["q"]
        keyboard.append([InlineKeyboardButton(
            f"{item['category_label'].split()[0]} {short_q}",
            callback_data=f"q_{item['id']}"
        )])
    keyboard.append([InlineKeyboardButton("🏠 Menu principal", callback_data="main_menu")])

    await update.message.reply_text(
        f"🔍 *Résultats pour \"{query}\"* — {len(results)} trouvé(s) :\n\n"
        "Clique sur une question pour voir la réponse 👇",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )
