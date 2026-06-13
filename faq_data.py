# ============================================================
#  faq_data.py  –  Base de données des Q&A (Darija + Français)
#  Matières : Algo, Programmation, Réseaux, SQL, Maths Info
# ============================================================

FAQ = {

    # ── 1. ALGORITHMIQUE & STRUCTURES DE DONNÉES ─────────────────────────
    "algo": {
        "label": "📊 Algorithmique & Structures de données",
        "questions": [
            {
                "id": "algo_1",
                "q": "Ach hiya la complexité temporelle ? (C'est quoi la complexité temporelle ?)",
                "a": (
                    "⏱️ *Complexité Temporelle*\n\n"
                    "La complexité temporelle = *combien d'opérations* fait l'algo selon la taille de l'entrée *n*.\n\n"
                    "📌 *Les notations principales :*\n"
                    "• *O(1)* → Temps constant (accès tableau direct)\n"
                    "• *O(log n)* → Logarithmique (recherche binaire)\n"
                    "• *O(n)* → Linéaire (parcours simple)\n"
                    "• *O(n log n)* → Tri rapide (QuickSort, MergeSort)\n"
                    "• *O(n²)* → Quadratique (boucles imbriquées)\n\n"
                    "💡 *Exemple :*\n"
                    "```\n"
                    "for i in range(n):      # O(n)\n"
                    "    for j in range(n):  # O(n)\n"
                    "        print(i, j)    # → Total : O(n²)\n"
                    "```"
                ),
            },
            {
                "id": "algo_2",
                "q": "Ach howa l'algorithme de tri par insertion ? (Tri par insertion ?)",
                "a": (
                    "🔢 *Tri par Insertion*\n\n"
                    "L'idée : on prend chaque élément et on l'insère à *sa bonne place* dans la partie déjà triée.\n\n"
                    "```python\n"
                    "def tri_insertion(tab):\n"
                    "    for i in range(1, len(tab)):\n"
                    "        cle = tab[i]\n"
                    "        j = i - 1\n"
                    "        while j >= 0 and tab[j] > cle:\n"
                    "            tab[j + 1] = tab[j]\n"
                    "            j -= 1\n"
                    "        tab[j + 1] = cle\n"
                    "    return tab\n"
                    "```\n\n"
                    "📊 Complexité : *O(n²)* worst case, *O(n)* best case\n"
                    "✅ Bon pour les petits tableaux ou presque triés"
                ),
            },
            {
                "id": "algo_3",
                "q": "Ach hiya les structures de données principales ?",
                "a": (
                    "🗂️ *Structures de Données Principales*\n\n"
                    "• *Tableau (Array)* → Accès direct O(1), taille fixe\n"
                    "• *Liste chaînée* → Insertion O(1), accès O(n)\n"
                    "• *Pile (Stack)* → LIFO — dernier entré, premier sorti\n"
                    "• *File (Queue)* → FIFO — premier entré, premier sorti\n"
                    "• *Arbre binaire* → Recherche O(log n) si équilibré\n"
                    "• *Table de hachage* → Accès/insertion O(1) en moyenne\n"
                    "• *Graphe* → Modélise des relations (BFS, DFS)\n\n"
                    "💡 *Astuce Darija :* Pile = *brikss* (tu empiles les briques 😄)"
                ),
            },
            {
                "id": "algo_4",
                "q": "Kifach kaykhdm l'algorithme de recherche binaire ? (Recherche binaire ?)",
                "a": (
                    "🔍 *Recherche Binaire (Binary Search)*\n\n"
                    "Conditions : le tableau doit être *trié* !\n\n"
                    "```python\n"
                    "def recherche_binaire(tab, cible):\n"
                    "    gauche, droite = 0, len(tab) - 1\n"
                    "    while gauche <= droite:\n"
                    "        milieu = (gauche + droite) // 2\n"
                    "        if tab[milieu] == cible:\n"
                    "            return milieu\n"
                    "        elif tab[milieu] < cible:\n"
                    "            gauche = milieu + 1\n"
                    "        else:\n"
                    "            droite = milieu - 1\n"
                    "    return -1  # machi mawjoud\n"
                    "```\n\n"
                    "📊 Complexité : *O(log n)* — très rapide !\n"
                    "Ex : chercher dans 1 million d'éléments → max *20 étapes*"
                ),
            },
            {
                "id": "algo_5",
                "q": "Ach howa la récursivité ? (C'est quoi la récursion ?)",
                "a": (
                    "🔄 *Récursivité*\n\n"
                    "Une fonction *s'appelle elle-même* jusqu'à atteindre un cas de base.\n\n"
                    "```python\n"
                    "def factorielle(n):\n"
                    "    if n == 0:          # Cas de base\n"
                    "        return 1\n"
                    "    return n * factorielle(n - 1)  # Appel récursif\n"
                    "\n"
                    "# factorielle(4) = 4 × 3 × 2 × 1 = 24\n"
                    "```\n\n"
                    "⚠️ *Attention :* Toujours avoir un cas de base sinon → *Stack Overflow !*\n"
                    "💡 Utilisé dans : arbres, graphes, tri fusion, backtracking"
                ),
            },
        ],
    },

    # ── 2. PROGRAMMATION C/C++/Java/Python ───────────────────────────────
    "prog": {
        "label": "💻 Programmation (C / C++ / Java / Python)",
        "questions": [
            {
                "id": "prog_1",
                "q": "Ach hiya la différence bine C et C++ ?",
                "a": (
                    "⚖️ *C vs C++*\n\n"
                    "| Critère | C | C++ |\n"
                    "|---------|---|-----|\n"
                    "| Paradigme | Procédural | Procédural + OOP |\n"
                    "| Classes | ❌ | ✅ |\n"
                    "| STL | ❌ | ✅ (vector, map…) |\n"
                    "| Gestion mémoire | malloc/free | new/delete |\n"
                    "| Utilisation | Systèmes, OS | Jeux, apps complexes |\n\n"
                    "💡 *En résumé Darija :* C++ = C + OOP + des outils en plus"
                ),
            },
            {
                "id": "prog_2",
                "q": "Kifach kayn les pointeurs en C ? (Les pointeurs en C ?)",
                "a": (
                    "📌 *Les Pointeurs en C*\n\n"
                    "Un pointeur = *variable qui stocke une adresse mémoire*.\n\n"
                    "```c\n"
                    "int x = 10;\n"
                    "int *p = &x;   // p pointe vers x\n\n"
                    "printf(\"%d\", *p);  // Affiche 10 (déréférencement)\n"
                    "printf(\"%p\", p);   // Affiche l'adresse de x\n"
                    "```\n\n"
                    "🧠 *Concepts clés :*\n"
                    "• `&x` → adresse de x\n"
                    "• `*p` → valeur à l'adresse p\n"
                    "• Pointeur NULL → `int *p = NULL;`\n\n"
                    "⚠️ Oubli de libérer la mémoire → *Memory Leak* !"
                ),
            },
            {
                "id": "prog_3",
                "q": "Ach hiya la POO (Programmation Orientée Objet) ?",
                "a": (
                    "🏗️ *POO — Programmation Orientée Objet*\n\n"
                    "*4 Piliers fondamentaux :*\n\n"
                    "1️⃣ *Encapsulation* — Cacher les données internes\n"
                    "2️⃣ *Héritage* — Une classe hérite d'une autre\n"
                    "3️⃣ *Polymorphisme* — Même méthode, comportements différents\n"
                    "4️⃣ *Abstraction* — Exposer uniquement l'essentiel\n\n"
                    "```python\n"
                    "class Animal:\n"
                    "    def __init__(self, nom):\n"
                    "        self.nom = nom\n"
                    "    def parler(self):\n"
                    "        pass\n\n"
                    "class Chien(Animal):       # Héritage\n"
                    "    def parler(self):      # Polymorphisme\n"
                    "        return 'Woof!'\n"
                    "```"
                ),
            },
            {
                "id": "prog_4",
                "q": "Ach hiya la différence bine Java et Python ?",
                "a": (
                    "☕🐍 *Java vs Python*\n\n"
                    "| Critère | Java | Python |\n"
                    "|---------|------|--------|\n"
                    "| Typage | Statique | Dynamique |\n"
                    "| Syntaxe | Verbeux | Simple |\n"
                    "| Vitesse | Plus rapide | Plus lent |\n"
                    "| Compilation | JVM | Interprété |\n"
                    "| Usage | Enterprise, Android | Data Science, Web, IA |\n\n"
                    "```java\n"
                    "// Java\n"
                    "System.out.println(\"Hello World\");\n"
                    "```\n"
                    "```python\n"
                    "# Python\n"
                    "print(\"Hello World\")\n"
                    "```\n\n"
                    "💡 *Darija :* Python = *ssahl* (plus facile à apprendre)"
                ),
            },
            {
                "id": "prog_5",
                "q": "Ach howa le débogage (debugging) ? Kifach ndebug mon code ?",
                "a": (
                    "🐛 *Débogage (Debugging)*\n\n"
                    "*Techniques essentielles :*\n\n"
                    "1️⃣ *Print debugging* (le plus simple)\n"
                    "```python\n"
                    "print(f'Valeur de x = {x}')  # Ajoute des prints stratégiques\n"
                    "```\n\n"
                    "2️⃣ *Utiliser un debugger* (VS Code : F5 → Breakpoints)\n\n"
                    "3️⃣ *Lire les messages d'erreur* — La ligne d'erreur est *ton amie* !\n\n"
                    "4️⃣ *Rubber Duck Debugging* — Explique ton code à voix haute 🦆\n\n"
                    "⚠️ *Erreurs communes :*\n"
                    "• `IndexError` → Accès hors tableau\n"
                    "• `NullPointerException` → Pointeur/objet null\n"
                    "• `Segmentation Fault` (C) → Accès mémoire interdit"
                ),
            },
        ],
    },

    # ── 3. RÉSEAUX & SYSTÈMES ────────────────────────────────────────────
    "reseaux": {
        "label": "🌐 Réseaux & Systèmes",
        "questions": [
            {
                "id": "res_1",
                "q": "Ach hiya les couches du modèle OSI ?",
                "a": (
                    "🌐 *Modèle OSI — 7 Couches*\n\n"
                    "```\n"
                    "7 — Application   (HTTP, FTP, DNS)\n"
                    "6 — Présentation  (Chiffrement, Compression)\n"
                    "5 — Session       (Gestion des connexions)\n"
                    "4 — Transport     (TCP, UDP)\n"
                    "3 — Réseau        (IP, routage)\n"
                    "2 — Liaison       (MAC, Ethernet)\n"
                    "1 — Physique      (Câbles, Wi-Fi)\n"
                    "```\n\n"
                    "🧠 *Moyen mémo Darija :*\n"
                    "«*Avec Peu de Temps, Rien ne Laisse Paraître*» (A-P-T-R-N-L-P)"
                ),
            },
            {
                "id": "res_2",
                "q": "Ach hiya la différence bine TCP et UDP ?",
                "a": (
                    "🔗 *TCP vs UDP*\n\n"
                    "| Critère | TCP | UDP |\n"
                    "|---------|-----|-----|\n"
                    "| Connexion | Orienté connexion | Sans connexion |\n"
                    "| Fiabilité | ✅ Garantie | ❌ Non garantie |\n"
                    "| Vitesse | Plus lent | Plus rapide |\n"
                    "| Ordre paquets | ✅ Garanti | ❌ Non garanti |\n"
                    "| Usage | Web, Email, FTP | Vidéo, Gaming, DNS |\n\n"
                    "💡 *Darija :* TCP = *matman* (fiable), UDP = *srit* (rapide mais risqué)"
                ),
            },
            {
                "id": "res_3",
                "q": "Ach hiya l'adresse IP et le masque de sous-réseau ?",
                "a": (
                    "🌍 *Adresse IP & Masque*\n\n"
                    "*IPv4 :* 4 octets séparés par des points\n"
                    "Exemple : `192.168.1.10`\n\n"
                    "*Classes d'adresses :*\n"
                    "• Classe A : `1.0.0.0` → `126.0.0.0` (grands réseaux)\n"
                    "• Classe B : `128.0.0.0` → `191.255.0.0`\n"
                    "• Classe C : `192.0.0.0` → `223.255.255.0` (petits réseaux)\n\n"
                    "*Masque de sous-réseau :*\n"
                    "`255.255.255.0` = `/24` → 254 hôtes possibles\n\n"
                    "```\n"
                    "IP      : 192.168.1.10\n"
                    "Masque  : 255.255.255.0\n"
                    "Réseau  : 192.168.1.0\n"
                    "Hôtes   : .1 à .254\n"
                    "```"
                ),
            },
            {
                "id": "res_4",
                "q": "Ach hiya les commandes Linux les plus importantes ?",
                "a": (
                    "🐧 *Commandes Linux Essentielles*\n\n"
                    "```bash\n"
                    "# Navigation\n"
                    "ls -la          # Lister fichiers\n"
                    "cd /chemin      # Changer dossier\n"
                    "pwd             # Dossier actuel\n\n"
                    "# Fichiers\n"
                    "cp src dest     # Copier\n"
                    "mv src dest     # Déplacer/Renommer\n"
                    "rm -rf dossier  # Supprimer (⚠️ attention !)\n"
                    "cat fichier     # Afficher contenu\n\n"
                    "# Réseau\n"
                    "ping google.com # Tester connexion\n"
                    "ifconfig        # Voir IP\n"
                    "netstat -tulpn  # Ports ouverts\n\n"
                    "# Permissions\n"
                    "chmod 755 fichier  # rwxr-xr-x\n"
                    "sudo commande      # Admin\n"
                    "```"
                ),
            },
            {
                "id": "res_5",
                "q": "Ach howa le protocole HTTP/HTTPS ?",
                "a": (
                    "🌐 *HTTP / HTTPS*\n\n"
                    "*HTTP* = HyperText Transfer Protocol\n"
                    "*HTTPS* = HTTP + *chiffrement TLS/SSL* (🔒)\n\n"
                    "*Méthodes HTTP principales :*\n"
                    "• `GET` → Récupérer des données\n"
                    "• `POST` → Envoyer des données\n"
                    "• `PUT` → Modifier une ressource\n"
                    "• `DELETE` → Supprimer\n\n"
                    "*Codes de statut :*\n"
                    "• `200` ✅ OK\n"
                    "• `404` ❌ Page non trouvée\n"
                    "• `500` 💥 Erreur serveur\n"
                    "• `301` 🔀 Redirection permanente\n\n"
                    "💡 Port HTTP = *80*, Port HTTPS = *443*"
                ),
            },
        ],
    },

    # ── 4. BASE DE DONNÉES SQL ───────────────────────────────────────────
    "sql": {
        "label": "🗄️ Base de Données (SQL)",
        "questions": [
            {
                "id": "sql_1",
                "q": "Ach hiya les commandes SQL de base ?",
                "a": (
                    "🗄️ *Commandes SQL Fondamentales*\n\n"
                    "```sql\n"
                    "-- Créer une table\n"
                    "CREATE TABLE etudiants (\n"
                    "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
                    "    nom VARCHAR(100) NOT NULL,\n"
                    "    note FLOAT\n"
                    ");\n\n"
                    "-- Insérer\n"
                    "INSERT INTO etudiants (nom, note)\n"
                    "VALUES ('Ahmed', 15.5);\n\n"
                    "-- Sélectionner\n"
                    "SELECT * FROM etudiants WHERE note >= 10;\n\n"
                    "-- Modifier\n"
                    "UPDATE etudiants SET note = 16 WHERE nom = 'Ahmed';\n\n"
                    "-- Supprimer\n"
                    "DELETE FROM etudiants WHERE id = 1;\n"
                    "```"
                ),
            },
            {
                "id": "sql_2",
                "q": "Ach hiya les JOINs en SQL ?",
                "a": (
                    "🔗 *Les JOINs en SQL*\n\n"
                    "Les JOINs permettent de *combiner des tables*.\n\n"
                    "```sql\n"
                    "-- INNER JOIN : seulement les correspondances\n"
                    "SELECT e.nom, m.matiere\n"
                    "FROM etudiants e\n"
                    "INNER JOIN modules m ON e.id = m.etudiant_id;\n\n"
                    "-- LEFT JOIN : tout de gauche + correspondances\n"
                    "SELECT e.nom, m.matiere\n"
                    "FROM etudiants e\n"
                    "LEFT JOIN modules m ON e.id = m.etudiant_id;\n"
                    "```\n\n"
                    "*Types de JOIN :*\n"
                    "• `INNER JOIN` → Intersection ∩\n"
                    "• `LEFT JOIN` → Tout de gauche\n"
                    "• `RIGHT JOIN` → Tout de droite\n"
                    "• `FULL JOIN` → Union ∪"
                ),
            },
            {
                "id": "sql_3",
                "q": "Ach hiya la normalisation des bases de données ?",
                "a": (
                    "📐 *Normalisation BDD*\n\n"
                    "Objectif : *éliminer la redondance* et garantir l'intégrité.\n\n"
                    "*Formes Normales :*\n\n"
                    "• *1NF* → Chaque cellule contient une valeur atomique\n"
                    "• *2NF* → 1NF + pas de dépendance partielle\n"
                    "• *3NF* → 2NF + pas de dépendance transitive\n"
                    "• *BCNF* → Forme de Boyce-Codd (plus stricte)\n\n"
                    "💡 *Exemple problème :*\n"
                    "```\n"
                    "❌ Mauvais :\n"
                    "etudiant_id | nom   | matiere | prof_matiere\n"
                    "1           | Ahmed | SQL     | Prof. Hassan\n\n"
                    "✅ Correct (3NF) :\n"
                    "Table etudiants + Table matieres + Table profs\n"
                    "```"
                ),
            },
            {
                "id": "sql_4",
                "q": "Ach hiya la différence bine SQL et NoSQL ?",
                "a": (
                    "⚖️ *SQL vs NoSQL*\n\n"
                    "| Critère | SQL | NoSQL |\n"
                    "|---------|-----|-------|\n"
                    "| Structure | Tables fixes | Flexible (JSON…) |\n"
                    "| Schéma | Rigide | Dynamique |\n"
                    "| Transactions | ✅ ACID | ⚠️ Selon le système |\n"
                    "| Scalabilité | Verticale | Horizontale |\n"
                    "| Exemples | MySQL, PostgreSQL | MongoDB, Redis |\n\n"
                    "💡 *Quand utiliser quoi ?*\n"
                    "→ SQL : données structurées, relations complexes\n"
                    "→ NoSQL : Big Data, temps réel, données variables"
                ),
            },
            {
                "id": "sql_5",
                "q": "Ach hiya les index en SQL ? Kifach kaydiro l-performance ?",
                "a": (
                    "⚡ *Index SQL*\n\n"
                    "Un index = *structure de données* pour accélérer les requêtes.\n\n"
                    "```sql\n"
                    "-- Créer un index\n"
                    "CREATE INDEX idx_nom ON etudiants(nom);\n\n"
                    "-- Index unique\n"
                    "CREATE UNIQUE INDEX idx_email ON users(email);\n\n"
                    "-- Voir les index\n"
                    "SHOW INDEX FROM etudiants;\n"
                    "```\n\n"
                    "✅ *Avantages :* Requêtes SELECT très rapides\n"
                    "⚠️ *Inconvénients :* Ralentit INSERT/UPDATE, espace disque\n\n"
                    "💡 *Règle :* Ajouter des index sur les colonnes dans WHERE et JOIN"
                ),
            },
        ],
    },

    # ── 5. MATHÉMATIQUES INFORMATIQUES ──────────────────────────────────
    "maths": {
        "label": "🔢 Mathématiques Informatiques",
        "questions": [
            {
                "id": "math_1",
                "q": "Ach hiya l'algèbre de Boole ?",
                "a": (
                    "🔣 *Algèbre de Boole*\n\n"
                    "Système mathématique avec *deux valeurs* : 0 (Faux) et 1 (Vrai).\n\n"
                    "*Opérations fondamentales :*\n"
                    "```\n"
                    "AND (ET)  : 1 ∧ 1 = 1  |  1 ∧ 0 = 0\n"
                    "OR  (OU)  : 0 ∨ 1 = 1  |  0 ∨ 0 = 0\n"
                    "NOT (NON) : ¬1 = 0     |  ¬0 = 1\n"
                    "XOR (OU exclusif) : 1 ⊕ 1 = 0  |  1 ⊕ 0 = 1\n"
                    "```\n\n"
                    "*Lois importantes :*\n"
                    "• De Morgan : `¬(A ∧ B) = ¬A ∨ ¬B`\n"
                    "• Absorption : `A ∧ (A ∨ B) = A`\n\n"
                    "💡 Utilisé dans : circuits logiques, conditions `if`"
                ),
            },
            {
                "id": "math_2",
                "q": "Kifach kayn les systèmes de numération ? (binaire, hexa…)",
                "a": (
                    "🔢 *Systèmes de Numération*\n\n"
                    "| Système | Base | Chiffres |\n"
                    "|---------|------|----------|\n"
                    "| Décimal | 10 | 0-9 |\n"
                    "| Binaire | 2 | 0, 1 |\n"
                    "| Octal | 8 | 0-7 |\n"
                    "| Hexadécimal | 16 | 0-9, A-F |\n\n"
                    "*Conversions :*\n"
                    "```\n"
                    "42 (décimal)\n"
                    "→ Binaire   : 101010\n"
                    "→ Octal     : 52\n"
                    "→ Hexa      : 2A\n"
                    "```\n\n"
                    "💡 *Astuce :* Hexa très utilisé en mémoire, couleurs CSS, adresses MAC"
                ),
            },
            {
                "id": "math_3",
                "q": "Ach hiya la théorie des graphes ?",
                "a": (
                    "📊 *Théorie des Graphes*\n\n"
                    "Un graphe G = (V, E) où :\n"
                    "• *V* = Sommets (Vertices / nœuds)\n"
                    "• *E* = Arêtes (Edges / liens)\n\n"
                    "*Types de graphes :*\n"
                    "• *Orienté (Digraphe)* → Arêtes avec direction →\n"
                    "• *Non orienté* → Arêtes bidirectionnelles\n"
                    "• *Pondéré* → Arêtes avec des poids (distances)\n\n"
                    "*Algorithmes importants :*\n"
                    "• *BFS* (Largeur) → Plus court chemin non pondéré\n"
                    "• *DFS* (Profondeur) → Détection de cycles\n"
                    "• *Dijkstra* → Plus court chemin pondéré\n\n"
                    "💡 Application : GPS, réseaux sociaux, Internet"
                ),
            },
            {
                "id": "math_4",
                "q": "Ach hiya la logique des prédicats ?",
                "a": (
                    "🧮 *Logique des Prédicats*\n\n"
                    "Extension de la logique propositionnelle avec des *quantificateurs*.\n\n"
                    "*Quantificateurs :*\n"
                    "• *∀ (Pour tout)* : ∀x P(x) → P est vrai pour tous les x\n"
                    "• *∃ (Il existe)* : ∃x P(x) → P est vrai pour au moins un x\n\n"
                    "*Exemples :*\n"
                    "```\n"
                    "∀x (Etudiant(x) → Inscrit(x))  \n"
                    "→ Tout étudiant est inscrit\n\n"
                    "∃x (Etudiant(x) ∧ Admis(x))\n"
                    "→ Il existe un étudiant admis\n"
                    "```\n\n"
                    "💡 Fondement de : bases de données, IA, vérification de programmes"
                ),
            },
            {
                "id": "math_5",
                "q": "Ach hiya la combinatoire ? (Permutations, Combinaisons)",
                "a": (
                    "🎲 *Combinatoire*\n\n"
                    "*Factorielle :* n! = n × (n-1) × … × 1\n"
                    "Exemple : 4! = 24\n\n"
                    "*Permutations* (ordre important) :\n"
                    "```\n"
                    "P(n) = n!\n"
                    "P(n,k) = n! / (n-k)!   → k éléments parmi n\n"
                    "```\n\n"
                    "*Combinaisons* (ordre non important) :\n"
                    "```\n"
                    "C(n,k) = n! / (k! × (n-k)!)\n"
                    "C(5,2) = 10  → choisir 2 parmi 5\n"
                    "```\n\n"
                    "💡 *Application :* complexité algorithmique, probabilités, cryptographie"
                ),
            },
        ],
    },
}

# ── Index plat pour la recherche ─────────────────────────────────────────────
ALL_QA = []
for cat_key, cat_data in FAQ.items():
    for item in cat_data["questions"]:
        ALL_QA.append({
            "id": item["id"],
            "category": cat_key,
            "category_label": cat_data["label"],
            "q": item["q"],
            "a": item["a"],
        })
