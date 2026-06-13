# ============================================================
#  quiz_data.py  –  Questions basées sur le Programme Officiel
#  Ministère de l'Éducation Nationale — Tronc Commun (2005)
#  4 Modules : Systèmes | Logiciels | Algorithmique | Réseaux
# ============================================================

# ── QUESTIONS DU MATIN (8h00) — Concept du jour ─────────────
MORNING_QUESTIONS = [

    # ════════════════════════════════════════
    # MODULE 1 — Généralités sur les systèmes
    # ════════════════════════════════════════
    {
        "id": "mq_1",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi l'informatique ?*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "L'informatique est la *science du traitement automatique de l'information* "
            "à l'aide d'un ordinateur.\n\n"
            "📌 *3 mots clés à retenir :*\n"
            "• *Information* → les données\n"
            "• *Traitement* → opérations sur les données\n"
            "• *Automatique* → fait par la machine\n\n"
            "💡 *Exemple :* quand tu calcules ta moyenne avec Excel, "
            "c'est de l'informatique !"
        ),
    },
    {
        "id": "mq_2",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quels sont les composants principaux d'un ordinateur ?*\n\n"
            "Kteb jawabek f rasek avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Un ordinateur est composé de :\n\n"
            "• 🧠 *Unité Centrale (CPU)* → traite les données\n"
            "• 💾 *Mémoire RAM* → stockage temporaire\n"
            "• 💿 *Disque dur* → stockage permanent\n"
            "• ⌨️ *Périphériques d'entrée* → clavier, souris\n"
            "• 🖥️ *Périphériques de sortie* → écran, imprimante\n\n"
            "📌 *Schéma fonctionnel :*\n"
            "Entrée → Traitement → Sortie"
        ),
    },
    {
        "id": "mq_3",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quelle est la différence entre logiciel de base "
            "et logiciel d'application ?*\n\n"
            "Fkker mezyan avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "*Logiciel de base :*\n"
            "→ Gère le matériel et fait fonctionner l'ordinateur\n"
            "→ Exemple : Windows, Linux, macOS\n\n"
            "*Logiciel d'application :*\n"
            "→ Permet à l'utilisateur de réaliser des tâches spécifiques\n"
            "→ Exemple : Word, Excel, navigateur web\n\n"
            "💡 *Analogie :* le logiciel de base = moteur de voiture / "
            "logiciel d'application = ce qu'on fait avec la voiture !"
        ),
    },
    {
        "id": "mq_4",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quelle est la différence entre la RAM et le disque dur ?*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "• *RAM* → mémoire *temporaire*\n"
            "  → Se vide quand on éteint l'ordinateur\n"
            "  → Rapide mais petite capacité\n\n"
            "• *Disque dur* → mémoire *permanente*\n"
            "  → Garde les données même sans électricité\n"
            "  → Plus lent mais grande capacité\n\n"
            "💡 *Analogie Darija :*\n"
            "RAM = ce que tu retiens pendant cours\n"
            "Disque dur = cahier où tu notes pour ne pas oublier 📓"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 2 — Les Logiciels
    # ════════════════════════════════════════
    {
        "id": "mq_5",
        "category": "⚙️ Système d'exploitation",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi un système d'exploitation ? Donne un exemple.*\n\n"
            "Fkker avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Le *système d'exploitation (OS)* est un logiciel qui :\n"
            "• Gère les ressources de l'ordinateur (mémoire, processeur)\n"
            "• Fait le lien entre l'utilisateur et le matériel\n"
            "• Permet d'exécuter d'autres programmes\n\n"
            "📌 *Exemples :* Windows, Linux, macOS, Android\n\n"
            "💡 Sans OS, l'ordinateur ne peut rien faire !"
        ),
    },
    {
        "id": "mq_6",
        "category": "⚙️ Système d'exploitation",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quelle est la différence entre un fichier et un dossier ?*\n\n"
            "Kteb jawabek avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "*Fichier :*\n"
            "→ Contient des données (texte, image, vidéo...)\n"
            "→ A une extension : .docx / .jpg / .mp3\n\n"
            "*Dossier :*\n"
            "→ Contient des fichiers et d'autres dossiers\n"
            "→ Permet d'organiser les fichiers\n\n"
            "📌 *Opérations possibles :*\n"
            "Créer | Copier | Déplacer | Renommer | Supprimer"
        ),
    },
    {
        "id": "mq_7",
        "category": "📝 Traitement de texte",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quelle est la différence entre la mise en forme des caractères "
            "et la mise en forme des paragraphes ?*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "*Mise en forme des caractères :*\n"
            "→ S'applique aux lettres/mots sélectionnés\n"
            "→ Police, taille, gras, italique, couleur...\n\n"
            "*Mise en forme des paragraphes :*\n"
            "→ S'applique à tout un bloc de texte\n"
            "→ Alignement, interligne, retrait, bordures...\n\n"
            "💡 *Astuce :* pour aligner un paragraphe → Ctrl+E (centré) "
            "/ Ctrl+J (justifié)"
        ),
    },
    {
        "id": "mq_8",
        "category": "📊 Tableur",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi une formule dans un tableur ? "
            "Donne un exemple simple.*\n\n"
            "Fkker avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Une *formule* dans un tableur (Excel/Calc) est une expression "
            "qui calcule automatiquement un résultat.\n\n"
            "📌 *Exemples :*\n"
            "```\n"
            "=A1+B1       → addition\n"
            "=SOMME(A1:A5) → somme d'une plage\n"
            "=MOYENNE(B1:B10) → moyenne\n"
            "=A1*B1       → multiplication\n"
            "```\n\n"
            "⚠️ Toute formule commence par le signe *=*"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 3 — Algorithmique et programmation
    # ════════════════════════════════════════
    {
        "id": "mq_9",
        "category": "📊 Algorithmique",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi un algorithme ? Donne un exemple de la vie quotidienne.*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Un *algorithme* est une suite d'étapes logiques et ordonnées "
            "pour résoudre un problème.\n\n"
            "📌 *Exemple — Préparer du thé :*\n"
            "1. Faire bouillir de l'eau\n"
            "2. Mettre du thé dans la théière\n"
            "3. Verser l'eau chaude\n"
            "4. Attendre 3 minutes\n"
            "5. Servir\n\n"
            "💡 Un algorithme doit être : *précis, ordonné et fini*"
        ),
    },
    {
        "id": "mq_10",
        "category": "📊 Algorithmique",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi une variable en algorithmique ?*\n\n"
            "Kteb jawabek avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Une *variable* est un espace mémoire qui stocke une valeur "
            "pouvant changer pendant l'exécution.\n\n"
            "📌 *Caractéristiques :*\n"
            "• Un *nom* (identifiant)\n"
            "• Un *type* (entier, réel, chaîne, booléen)\n"
            "• Une *valeur* qui peut changer\n\n"
            "```\n"
            "Variable age : Entier\n"
            "Variable nom : Chaîne\n"
            "Variable moyenne : Réel\n"
            "```\n\n"
            "💡 *Analogie :* une variable = une boîte avec une étiquette !"
        ),
    },
    {
        "id": "mq_11",
        "category": "📊 Algorithmique",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi l'affectation en algorithmique ?*\n\n"
            "Fkker avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "L'*affectation* est l'instruction qui donne une valeur à une variable.\n\n"
            "📌 *Syntaxe :*\n"
            "```\n"
            "variable ← valeur\n"
            "age ← 16\n"
            "nom ← 'Amal'\n"
            "somme ← a + b\n"
            "```\n\n"
            "⚠️ *Attention :*\n"
            "```\n"
            "x ← 5     → x vaut 5\n"
            "x ← x + 1 → x vaut maintenant 6\n"
            "```\n\n"
            "La valeur ancienne est *remplacée* par la nouvelle !"
        ),
    },
    {
        "id": "mq_12",
        "category": "📊 Algorithmique",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi la structure sélective (SI...ALORS) ?*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "La *structure sélective* permet d'exécuter des instructions "
            "selon une condition.\n\n"
            "📌 *Syntaxe :*\n"
            "```\n"
            "SI condition ALORS\n"
            "   instructions si vrai\n"
            "SINON\n"
            "   instructions si faux\n"
            "FIN SI\n"
            "```\n\n"
            "📌 *Exemple :*\n"
            "```\n"
            "SI note >= 10 ALORS\n"
            "   Écrire('Admis')\n"
            "SINON\n"
            "   Écrire('Ajourné')\n"
            "FIN SI\n"
            "```"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 4 — Réseaux et Internet
    # ════════════════════════════════════════
    {
        "id": "mq_13",
        "category": "🌐 Réseaux et Internet",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *C'est quoi un réseau informatique et quels sont ses avantages ?*\n\n"
            "Fkker avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "Un *réseau informatique* est un ensemble d'ordinateurs "
            "connectés pour partager des ressources et des informations.\n\n"
            "📌 *Avantages :*\n"
            "• Partager des fichiers et imprimantes\n"
            "• Communiquer (email, chat)\n"
            "• Accéder à Internet\n"
            "• Travailler en groupe sur les mêmes données\n\n"
            "📌 *Inconvénients :*\n"
            "• Risques de piratage\n"
            "• Virus qui se propagent"
        ),
    },
    {
        "id": "mq_14",
        "category": "🌐 Réseaux et Internet",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quelle est la différence entre LAN, MAN et WAN ?*\n\n"
            "Kteb jawabek avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "• *LAN* (Local Area Network)\n"
            "  → Réseau local — dans un bâtiment ou une école\n\n"
            "• *MAN* (Metropolitan Area Network)\n"
            "  → Réseau métropolitain — une ville entière\n\n"
            "• *WAN* (Wide Area Network)\n"
            "  → Réseau étendu — un pays ou le monde\n"
            "  → Internet = le plus grand WAN !\n\n"
            "💡 *Astuce :* LAN=Local / MAN=Métropole / WAN=World"
        ),
    },
    {
        "id": "mq_15",
        "category": "🌐 Réseaux et Internet",
        "question": (
            "🌅 *Bonjour ! Concept du jour :*\n\n"
            "❓ *Quels sont les principaux services d'Internet ?*\n\n"
            "Réfléchis avant de voir la réponse 👇"
        ),
        "answer": (
            "✅ *Réponse :*\n\n"
            "📌 *Les services d'Internet :*\n\n"
            "• 🌍 *Web (WWW)* → navigation sur les sites web\n"
            "• 📧 *Email* → courrier électronique\n"
            "• 💬 *Chat* → communication en temps réel\n"
            "• 📁 *FTP* → transfert de fichiers\n"
            "• 🔍 *Moteur de recherche* → Google, Bing...\n\n"
            "⚠️ *Utilisation responsable :*\n"
            "Internet doit être utilisé avec respect des valeurs "
            "sociales, religieuses et citoyennes !"
        ),
    },
]

# ── QUIZ DU SOIR (18h00) — QCM Interactif ───────────────────
EVENING_QUIZZES = [

    # ════════════════════════════════════════
    # MODULE 1 — Généralités
    # ════════════════════════════════════════
    {
        "id": "eq_1",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🎯 *Quiz du soir — Systèmes*\n\n"
            "Parmi ces éléments, lequel est un *périphérique d'entrée* ?"
        ),
        "options": ["Imprimante", "Écran", "Clavier", "Haut-parleur"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Clavier*\n\n"
            "📌 *Périphériques d'ENTRÉE* (envoient données à l'ordinateur) :\n"
            "• Clavier ✅\n"
            "• Souris ✅\n"
            "• Scanner ✅\n"
            "• Microphone ✅\n\n"
            "📌 *Périphériques de SORTIE* (reçoivent données de l'ordinateur) :\n"
            "• Écran ❌\n"
            "• Imprimante ❌\n"
            "• Haut-parleur ❌"
        ),
    },
    {
        "id": "eq_2",
        "category": "🖥️ Systèmes Informatiques",
        "question": (
            "🎯 *Quiz du soir — Systèmes*\n\n"
            "Quelle est la fonction principale du *CPU* (processeur) ?"
        ),
        "options": [
            "Stocker les données de façon permanente",
            "Afficher les images sur l'écran",
            "Traiter et exécuter les instructions",
            "Connecter l'ordinateur à Internet"
        ],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Traiter et exécuter les instructions*\n\n"
            "Le *CPU* (Central Processing Unit) est le cerveau de l'ordinateur.\n\n"
            "📌 *Ses fonctions :*\n"
            "• Exécute les instructions des programmes\n"
            "• Effectue les calculs arithmétiques et logiques\n"
            "• Coordonne le fonctionnement de tous les composants\n\n"
            "💡 Plus le CPU est rapide (GHz), plus l'ordinateur est performant !"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 2 — Logiciels
    # ════════════════════════════════════════
    {
        "id": "eq_3",
        "category": "⚙️ Système d'exploitation",
        "question": (
            "🎯 *Quiz du soir — OS*\n\n"
            "Laquelle de ces opérations *n'est PAS* une fonctionnalité "
            "d'un système d'exploitation ?"
        ),
        "options": [
            "Gestion des fichiers et dossiers",
            "Gestion de la mémoire",
            "Création d'un tableau Excel",
            "Gestion des périphériques"
        ],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Création d'un tableau Excel*\n\n"
            "Créer un tableau Excel est une fonctionnalité d'un "
            "*logiciel d'application* (tableur), pas du système d'exploitation.\n\n"
            "📌 *Fonctions du système d'exploitation :*\n"
            "• Gestion des fichiers et dossiers ✅\n"
            "• Gestion de la mémoire ✅\n"
            "• Gestion des périphériques ✅\n"
            "• Interface utilisateur ✅"
        ),
    },
    {
        "id": "eq_4",
        "category": "📝 Traitement de texte",
        "question": (
            "🎯 *Quiz du soir — Traitement de texte*\n\n"
            "Dans un traitement de texte, quel raccourci permet "
            "de *justifier* un paragraphe ?"
        ),
        "options": ["Ctrl+L", "Ctrl+E", "Ctrl+J", "Ctrl+R"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Ctrl+J*\n\n"
            "📌 *Raccourcis d'alignement à retenir :*\n"
            "• *Ctrl+L* → aligné à Gauche\n"
            "• *Ctrl+E* → centré (au milieu)\n"
            "• *Ctrl+J* → Justifié (des deux côtés)\n"
            "• *Ctrl+R* → aligné à droite\n\n"
            "💡 *Astuce :* J = Justifié / E = cEntré"
        ),
    },
    {
        "id": "eq_5",
        "category": "📊 Tableur",
        "question": (
            "🎯 *Quiz du soir — Tableur*\n\n"
            "Dans un tableur, quelle formule calcule la *moyenne* "
            "des cellules A1 à A5 ?"
        ),
        "options": [
            "=SOMME(A1:A5)",
            "=MOYENNE(A1:A5)",
            "=CALCUL(A1:A5)",
            "=MOY(A1:A5)"
        ],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : =MOYENNE(A1:A5)*\n\n"
            "📌 *Fonctions essentielles du tableur :*\n"
            "```\n"
            "=SOMME(A1:A5)    → additionne A1 jusqu'à A5\n"
            "=MOYENNE(A1:A5)  → calcule la moyenne\n"
            "=MAX(A1:A5)      → valeur la plus grande\n"
            "=MIN(A1:A5)      → valeur la plus petite\n"
            "=NB(A1:A5)       → compte les cellules\n"
            "```\n\n"
            "⚠️ Toute formule commence par *=*"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 3 — Algorithmique
    # ════════════════════════════════════════
    {
        "id": "eq_6",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quelle est la valeur de *x* après ces instructions ?\n\n"
            "```\nx ← 5\nx ← x + 3\n```"
        ),
        "options": ["5", "3", "8", "15"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : 8*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\nx ← 5      → x vaut 5\nx ← x + 3  → x vaut 5 + 3 = 8\n```\n\n"
            "💡 L'affectation *remplace* l'ancienne valeur par la nouvelle.\n"
            "La valeur 5 est écrasée par 8."
        ),
    },
    {
        "id": "eq_7",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Qu'affiche cet algorithme si on entre *note = 12* ?\n\n"
            "```\nSI note >= 10 ALORS\n"
            "   Écrire('Admis')\nSINON\n"
            "   Écrire('Ajourné')\nFIN SI\n```"
        ),
        "options": ["Ajourné", "Admis", "12", "Rien"],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : Admis*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\nnote = 12\n12 >= 10 → VRAI\n→ on entre dans le ALORS\n→ Affiche : Admis\n```\n\n"
            "💡 La condition *12 >= 10* est vraie,\n"
            "donc on exécute le bloc ALORS et on ignore SINON."
        ),
    },
    {
        "id": "eq_8",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quel est le *type* approprié pour stocker une note scolaire "
            "comme *14.5* ?"
        ),
        "options": ["Entier", "Chaîne", "Réel", "Booléen"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Réel*\n\n"
            "📌 *Les types de données en algorithmique :*\n\n"
            "• *Entier* → nombres sans virgule : 5, 12, -3\n"
            "• *Réel* → nombres avec virgule : 14.5, 3.14\n"
            "• *Chaîne* → texte : 'Bonjour', 'Amal'\n"
            "• *Booléen* → VRAI ou FAUX seulement\n\n"
            "💡 14.5 a une virgule → c'est un *Réel*"
        ),
    },

    {
        "id": "eq_12",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quelle est la valeur de *z* après ces instructions ?\n\n"
            "```\na ← 10\nb ← 4\nz ← a - b * 2\n```"
        ),
        "options": ["12", "2", "8", "20"],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : 2*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\na ← 10\nb ← 4\nz ← 10 - 4 * 2\n  = 10 - 8\n  = 2\n```\n\n"
            "⚠️ *Priorité des opérations :*\n"
            "La multiplication ( * ) est calculée *avant* la soustraction ( - )\n"
            "Comme en mathématiques !"
        ),
    },
    {
        "id": "eq_13",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Qu'affiche cet algorithme ?\n\n"
            "```\nx ← 8\nSI x > 10 ALORS\n"
            "   Écrire('Grand')\nSINON\n"
            "   Écrire('Petit')\nFIN SI\n```"
        ),
        "options": ["Grand", "Petit", "8", "Rien"],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : Petit*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\nx = 8\n8 > 10 → FAUX\n→ on entre dans SINON\n→ Affiche : Petit\n```\n\n"
            "💡 La condition *8 > 10* est *fausse*,\n"
            "donc on ignore le bloc ALORS et on exécute SINON."
        ),
    },
    {
        "id": "eq_14",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quelle instruction permet de *lire* une valeur entrée par l'utilisateur ?"
        ),
        "options": ["Écrire", "Afficher", "Lire", "Stocker"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Lire*\n\n"
            "📌 *Les 3 instructions de base :*\n\n"
            "• *Lire(x)* → l'utilisateur saisit une valeur\n"
            "  (correspond à INPUT en programmation)\n\n"
            "• *Écrire(x)* → affiche une valeur à l'écran\n"
            "  (correspond à PRINT en programmation)\n\n"
            "• *x ← valeur* → affectation\n\n"
            "```\nLire(age)\nSI age >= 18 ALORS\n   Écrire('Majeur')\nFIN SI\n```"
        ),
    },
    {
        "id": "eq_15",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quel opérateur logique retourne *VRAI* seulement si "
            "*les deux conditions* sont vraies ?"
        ),
        "options": ["OU", "NON", "ET", "XOR"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : ET*\n\n"
            "📌 *Opérateurs logiques :*\n\n"
            "• *ET* → VRAI si les *deux* conditions sont vraies\n"
            "```\n5 > 3 ET 8 < 10 → VRAI\n5 > 3 ET 8 > 10 → FAUX\n```\n\n"
            "• *OU* → VRAI si *au moins une* condition est vraie\n"
            "```\n5 > 10 OU 3 < 7 → VRAI\n```\n\n"
            "• *NON* → inverse la condition\n"
            "```\nNON (5 > 3) → FAUX\n```"
        ),
    },
    {
        "id": "eq_16",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quel est le résultat de *7 MOD 3* ?\n"
            "(MOD = reste de la division entière)"
        ),
        "options": ["2", "1", "3", "4"],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : 1*\n\n"
            "📌 *Division entière :*\n"
            "```\n7 ÷ 3 = 2 (quotient) reste 1\nDonc 7 MOD 3 = 1\n```\n\n"
            "💡 *MOD est très utile pour :*\n"
            "• Vérifier si un nombre est pair :\n"
            "```\nSI x MOD 2 = 0 ALORS\n   Écrire('Pair')\nSINON\n   Écrire('Impair')\nFIN SI\n```"
        ),
    },
    {
        "id": "eq_17",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quelle est la valeur de *max* après ces instructions ?\n\n"
            "```\na ← 15\nb ← 9\nSI a > b ALORS\n"
            "   max ← a\nSINON\n   max ← b\nFIN SI\n```"
        ),
        "options": ["9", "15", "6", "24"],
        "correct": 1,
        "explanation": (
            "✅ *Réponse : 15*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\na = 15, b = 9\n15 > 9 → VRAI\n→ max ← a → max = 15\n```\n\n"
            "💡 C'est l'algorithme classique du *maximum de deux nombres* !\n"
            "Très important dans le programme du Tronc Commun."
        ),
    },
    {
        "id": "eq_18",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Parmi ces propositions, laquelle est un *identifiant valide* "
            "pour une variable ?"
        ),
        "options": ["2note", "note finale", "noteFinale", "note-eleve"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : noteFinale*\n\n"
            "📌 *Règles de nommage des variables :*\n\n"
            "• ❌ *2note* → commence par un chiffre\n"
            "• ❌ *note finale* → contient un espace\n"
            "• ✅ *noteFinale* → valide !\n"
            "• ❌ *note-eleve* → contient un tiret ( - )\n\n"
            "📌 *Règles à retenir :*\n"
            "• Commence par une *lettre*\n"
            "• Pas d'espaces ni de tirets\n"
            "• Pas de caractères spéciaux\n"
            "• Choisir un nom *significatif*"
        ),
    },
    {
        "id": "eq_19",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Combien de fois s'affiche *'Bonjour'* ?\n\n"
            "```\ni ← 1\nTANT QUE i <= 3 FAIRE\n"
            "   Écrire('Bonjour')\n   i ← i + 1\nFIN TANT QUE\n```"
        ),
        "options": ["1 fois", "2 fois", "3 fois", "4 fois"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : 3 fois*\n\n"
            "📌 *Trace d'exécution :*\n"
            "```\ni=1 → 1<=3 VRAI → Bonjour → i=2\ni=2 → 2<=3 VRAI → Bonjour → i=3\ni=3 → 3<=3 VRAI → Bonjour → i=4\ni=4 → 4<=3 FAUX → on arrête\n```\n\n"
            "💡 C'est la *structure répétitive* TANT QUE.\n"
            "Elle répète tant que la condition est vraie !"
        ),
    },
    {
        "id": "eq_20",
        "category": "📊 Algorithmique",
        "question": (
            "🎯 *Quiz du soir — Algo*\n\n"
            "Quel type de variable utiliser pour stocker *VRAI* ou *FAUX* ?"
        ),
        "options": ["Entier", "Réel", "Chaîne", "Booléen"],
        "correct": 3,
        "explanation": (
            "✅ *Réponse : Booléen*\n\n"
            "📌 *Les 4 types de données :*\n\n"
            "• *Entier* → 5, -3, 100\n"
            "• *Réel* → 3.14, 14.5\n"
            "• *Chaîne* → 'Bonjour', 'Amal'\n"
            "• *Booléen* → VRAI ou FAUX uniquement ✅\n\n"
            "💡 *Exemple d'utilisation :*\n"
            "```\nVariable estMajeur : Booléen\nestMajeur ← (age >= 18)\n```"
        ),
    },

    # ════════════════════════════════════════
    # MODULE 4 — Réseaux
    # ════════════════════════════════════════
    {
        "id": "eq_9",
        "category": "🌐 Réseaux",
        "question": (
            "🎯 *Quiz du soir — Réseaux*\n\n"
            "Quel type de réseau couvre *une salle de classe ou un lycée* ?"
        ),
        "options": ["WAN", "MAN", "LAN", "Internet"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : LAN*\n\n"
            "📌 *Typologie des réseaux :*\n\n"
            "• *LAN* → Local Area Network\n"
            "  Une salle, un lycée, un bâtiment ✅\n\n"
            "• *MAN* → Metropolitan Area Network\n"
            "  Une ville entière\n\n"
            "• *WAN* → Wide Area Network\n"
            "  Un pays ou plusieurs pays\n\n"
            "• *Internet* → le plus grand réseau mondial (WAN)"
        ),
    },
    {
        "id": "eq_10",
        "category": "🌐 Réseaux",
        "question": (
            "🎯 *Quiz du soir — Internet*\n\n"
            "Quel service Internet permet d'envoyer des *messages électroniques* ?"
        ),
        "options": ["Web (WWW)", "FTP", "Email", "Chat"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : Email*\n\n"
            "📌 *Services d'Internet :*\n\n"
            "• *Web (WWW)* → navigation sur les sites\n"
            "• *Email* → courrier électronique ✅\n"
            "• *FTP* → transfert de fichiers\n"
            "• *Chat* → communication instantanée\n\n"
            "💡 *Email = Electronic Mail*\n"
            "Pour envoyer un email il faut une adresse comme :\n"
            "nom@gmail.com"
        ),
    },
    {
        "id": "eq_11",
        "category": "🌐 Réseaux",
        "question": (
            "🎯 *Quiz du soir — Réseaux*\n\n"
            "Quelle topologie de réseau connecte tous les ordinateurs "
            "*à un point central* ?"
        ),
        "options": ["En bus", "En anneau", "En étoile", "En maille"],
        "correct": 2,
        "explanation": (
            "✅ *Réponse : En étoile*\n\n"
            "📌 *Topologies de réseaux :*\n\n"
            "• *En bus* → tous connectés sur un câble commun\n"
            "• *En anneau* → chaque machine connectée à 2 voisines\n"
            "• *En étoile* ✅ → tous connectés à un switch/hub central\n"
            "  C'est la plus utilisée aujourd'hui dans les lycées !\n\n"
            "💡 *Avantage de l'étoile :*\n"
            "Si un câble tombe en panne, les autres fonctionnent encore !"
        ),
    },
]

# Flat list pour accès par ID
ALL_QUIZZES = EVENING_QUIZZES
ALL_MORNING = MORNING_QUESTIONS