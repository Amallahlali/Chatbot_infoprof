# ============================================================
#  subscribers.py  –  Gestion des abonnés aux notifications
# ============================================================

import json
import os
import logging
from config import SUBSCRIBERS_FILE

logger = logging.getLogger(__name__)


def _load() -> set:
    """Charge les abonnés depuis le fichier JSON."""
    if not os.path.exists(SUBSCRIBERS_FILE):
        return set()
    try:
        with open(SUBSCRIBERS_FILE, "r") as f:
            data = json.load(f)
            return set(data.get("subscribers", []))
    except (json.JSONDecodeError, KeyError):
        return set()


def _save(subscribers: set) -> None:
    """Sauvegarde les abonnés dans le fichier JSON."""
    with open(SUBSCRIBERS_FILE, "w") as f:
        json.dump({"subscribers": list(subscribers)}, f)


def subscribe(user_id: int) -> bool:
    """Abonne un utilisateur. Retourne True si nouveau, False si déjà abonné."""
    subs = _load()
    if user_id in subs:
        return False
    subs.add(user_id)
    _save(subs)
    return True


def unsubscribe(user_id: int) -> bool:
    """Désabonne un utilisateur. Retourne True si trouvé et supprimé."""
    subs = _load()
    if user_id not in subs:
        return False
    subs.discard(user_id)
    _save(subs)
    return True


def get_all() -> list:
    """Retourne la liste de tous les abonnés."""
    return list(_load())


def count() -> int:
    """Nombre total d'abonnés."""
    return len(_load())


def is_subscribed(user_id: int) -> bool:
    """Vérifie si l'utilisateur est abonné."""
    return user_id in _load()
