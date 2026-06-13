# ============================================================
#  logger_data.py  –  Sauvegarde conversations + quiz
#  Crée 2 fichiers JSON dans le dossier du bot :
#    - conversations_log.json
#    - quiz_log.json
# ============================================================

import json
import os
from datetime import datetime

CONVERSATIONS_FILE = "conversations_log.json"
QUIZ_FILE          = "quiz_log.json"


# ══════════════════════════════════════════════════════════════
# Utilitaires
# ══════════════════════════════════════════════════════════════

def _load(filepath: str) -> list:
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def _save(filepath: str, data: list) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ══════════════════════════════════════════════════════════════
# 1. Logger une conversation AI
# ══════════════════════════════════════════════════════════════

def log_conversation(user_id: int, user_name: str, question: str, answer: str) -> None:
    """Sauvegarde une question posée à Claude AI avec sa réponse."""
    data = _load(CONVERSATIONS_FILE)
    data.append({
        "id": len(data) + 1,
        "user_id": user_id,
        "user_name": user_name,
        "question": question,
        "answer": answer[:500],   # Limiter la réponse à 500 chars
        "date": _now()
    })
    # Garder les 500 dernières entrées max
    if len(data) > 500:
        data = data[-500:]
    _save(CONVERSATIONS_FILE, data)


# ══════════════════════════════════════════════════════════════
# 2. Logger une réponse au quiz
# ══════════════════════════════════════════════════════════════

def log_quiz_answer(
    user_id: int,
    user_name: str,
    quiz_id: str,
    question: str,
    category: str,
    selected_option: str,
    correct_option: str,
    is_correct: bool
) -> None:
    """Sauvegarde la réponse d'un apprenant à un quiz QCM."""
    data = _load(QUIZ_FILE)
    data.append({
        "id": len(data) + 1,
        "user_id": user_id,
        "user_name": user_name,
        "quiz_id": quiz_id,
        "question": question[:200],
        "category": category,
        "selected_option": selected_option,
        "correct_option": correct_option,
        "is_correct": is_correct,
        "date": _now()
    })
    if len(data) > 1000:
        data = data[-1000:]
    _save(QUIZ_FILE, data)


# ══════════════════════════════════════════════════════════════
# 3. Lecture pour le dashboard
# ══════════════════════════════════════════════════════════════

def get_conversations(limit: int = 100) -> list:
    data = _load(CONVERSATIONS_FILE)
    return list(reversed(data[-limit:]))


def get_quiz_logs(limit: int = 200) -> list:
    data = _load(QUIZ_FILE)
    return list(reversed(data[-limit:]))


def get_quiz_stats() -> list:
    """Calcule les stats par question : total, correctes, taux."""
    data = _load(QUIZ_FILE)
    stats = {}
    for entry in data:
        qid = entry["quiz_id"]
        if qid not in stats:
            stats[qid] = {
                "quiz_id": qid,
                "question": entry["question"],
                "category": entry["category"],
                "total": 0,
                "correctes": 0
            }
        stats[qid]["total"] += 1
        if entry["is_correct"]:
            stats[qid]["correctes"] += 1

    result = []
    for s in stats.values():
        s["incorrectes"] = s["total"] - s["correctes"]
        s["taux_reussite"] = (
            round(100 * s["correctes"] / s["total"], 1)
            if s["total"] > 0 else 0
        )
        result.append(s)

    return sorted(result, key=lambda x: x["taux_reussite"])


def get_resume(subscribers_count: int) -> dict:
    conv = _load(CONVERSATIONS_FILE)
    quiz = _load(QUIZ_FILE)
    today = datetime.now().strftime("%Y-%m-%d")

    conv_today = [c for c in conv if c["date"].startswith(today)]
    quiz_today = [q for q in quiz if q["date"].startswith(today)]

    correct_today = sum(1 for q in quiz_today if q["is_correct"])
    taux = (
        round(100 * correct_today / len(quiz_today), 1)
        if quiz_today else 0
    )

    return {
        "apprenants_abonnes": subscribers_count,
        "questions_posees_aujourd_hui": len(conv_today),
        "quiz_repondus_aujourd_hui": len(quiz_today),
        "taux_reussite_global": taux,
        "total_conversations": len(conv),
        "total_quiz": len(quiz)
    }
