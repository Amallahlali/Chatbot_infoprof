// ============================================================
//  dashboard/server.js
//  Lit les fichiers JSON du bot et expose des API REST
//  Lance avec : node server.js
//  Accessible sur : http://localhost:3000
// ============================================================

const express = require('express');
const path    = require('path');
const fs      = require('fs');
const cors    = require('cors');

const app = express();
app.use(cors());
app.use(express.static(path.join(__dirname, 'public')));

// ── Chemins vers les fichiers du bot ─────────────────────────
const BOT_DIR            = path.join(__dirname, '..');
const CONVERSATIONS_FILE = path.join(BOT_DIR, 'conversations_log.json');
const QUIZ_FILE          = path.join(BOT_DIR, 'quiz_log.json');
const SUBSCRIBERS_FILE = path.join(BOT_DIR, 'subscribers.json');

// ── Utilitaires ───────────────────────────────────────────────
function readJSON(filepath) {
  try {
    if (!fs.existsSync(filepath)) return [];
    return JSON.parse(fs.readFileSync(filepath, 'utf-8'));
  } catch {
    return [];
  }
}

function getSubscribersCount() {
  try {
    const data = JSON.parse(fs.readFileSync(SUBSCRIBERS_FILE, 'utf-8'));
    return (data.subscribers || []).length;
  } catch {
    return 0;
  }
}

function getToday() {
  return new Date().toISOString().slice(0, 10);
}

// ══════════════════════════════════════════════════════════════
// API 1 — Résumé général
// ══════════════════════════════════════════════════════════════
app.get('/api/resume', (req, res) => {
  const today = getToday();
  const conv  = readJSON(CONVERSATIONS_FILE);
  const quiz  = readJSON(QUIZ_FILE);

  const convToday = conv.filter(c => c.date && c.date.startsWith(today));
  const quizToday = quiz.filter(q => q.date && q.date.startsWith(today));
  const correctToday = quizToday.filter(q => q.is_correct).length;
  const taux = quizToday.length > 0
    ? Math.round(100 * correctToday / quizToday.length * 10) / 10
    : 0;

  res.json({
    apprenants_abonnes:            getSubscribersCount(),
    questions_posees_aujourd_hui:  convToday.length,
    quiz_repondus_aujourd_hui:     quizToday.length,
    taux_reussite_global:          taux,
    total_conversations:           conv.length,
    total_quiz:                    quiz.length
  });
});

// ══════════════════════════════════════════════════════════════
// API 2 — Historique des conversations (questions posées)
// ══════════════════════════════════════════════════════════════
app.get('/api/conversations', (req, res) => {
  const data  = readJSON(CONVERSATIONS_FILE);
  const limit = parseInt(req.query.limit) || 100;
  res.json([...data].reverse().slice(0, limit));
});

// ══════════════════════════════════════════════════════════════
// API 3 — Statistiques quiz par question
// ══════════════════════════════════════════════════════════════
app.get('/api/quiz-stats', (req, res) => {
  const data  = readJSON(QUIZ_FILE);
  const today = req.query.today === '1' ? getToday() : null;
  const filtered = today ? data.filter(q => q.date && q.date.startsWith(today)) : data;

  const map = {};
  for (const entry of filtered) {
    const key = entry.quiz_id;
    if (!map[key]) {
      map[key] = {
        quiz_id:    entry.quiz_id,
        question:   entry.question,
        category:   entry.category,
        total:      0,
        correctes:  0,
        incorrectes: 0,
        taux_reussite: 0
      };
    }
    map[key].total++;
    if (entry.is_correct) map[key].correctes++;
  }

  const result = Object.values(map).map(s => {
    s.incorrectes    = s.total - s.correctes;
    s.taux_reussite  = s.total > 0 ? Math.round(100 * s.correctes / s.total * 10) / 10 : 0;
    return s;
  });

  res.json(result.sort((a, b) => a.taux_reussite - b.taux_reussite));
});

// ══════════════════════════════════════════════════════════════
// API 4 — Log brut des quiz (qui a répondu quoi)
// ══════════════════════════════════════════════════════════════
app.get('/api/quiz-log', (req, res) => {
  const data  = readJSON(QUIZ_FILE);
  const limit = parseInt(req.query.limit) || 100;
  res.json([...data].reverse().slice(0, limit));
});

// ── Démarrage ─────────────────────────────────────────────────
app.listen(3000, () => {
  console.log('✅ Dashboard démarré sur http://localhost:3000');
  console.log(`📁 Bot dir: ${BOT_DIR}`);
});

// ══════════════════════════════════════════════════════════════
// API 5 — Statistiques par élève
// ══════════════════════════════════════════════════════════════
app.get('/api/eleves', (req, res) => {
  const conv  = readJSON(CONVERSATIONS_FILE);
  const quiz  = readJSON(QUIZ_FILE);
  const today = getToday();

  // Construire la liste des élèves depuis les deux logs
  const elevesMap = {};

  // Depuis conversations
  conv.forEach(c => {
    const id = c.user_id || c.user_name;
    if (!id) return;
    if (!elevesMap[id]) elevesMap[id] = { name: c.user_name || String(id), questions: [], quiz_answers: [] };
    elevesMap[id].questions.push(c.date || '');
  });

  // Depuis quiz
  quiz.forEach(q => {
    const id = q.user_id || q.user_name;
    if (!id) return;
    if (!elevesMap[id]) elevesMap[id] = { name: q.user_name || String(id), questions: [], quiz_answers: [] };
    elevesMap[id].quiz_answers.push({ date: q.date || '', is_correct: q.is_correct, category: q.category });
  });

  // Construire les stats par élève
  const result = Object.entries(elevesMap).map(([id, data]) => {
    // Questions par jour (7 derniers jours)
    const days = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date(); d.setDate(d.getDate() - i);
      days.push(d.toISOString().slice(0, 10));
    }
    const qByDay = days.map(d => ({
      date: d,
      count: data.questions.filter(q => q.startsWith(d)).length
    }));

    // Quiz stats
    const totalQuiz   = data.quiz_answers.length;
    const correctQuiz = data.quiz_answers.filter(q => q.is_correct).length;
    const tauxQuiz    = totalQuiz > 0 ? Math.round(100 * correctQuiz / totalQuiz * 10) / 10 : 0;

    // Quiz aujourd'hui
    const quizToday   = data.quiz_answers.filter(q => (q.date || '').startsWith(today)).length;
    const qToday      = data.questions.filter(q => q.startsWith(today)).length;

    // Dernière activité
    const allDates = [
      ...data.questions,
      ...data.quiz_answers.map(q => q.date || '')
    ].filter(Boolean).sort();
    const lastActivity = allDates.length > 0 ? allDates[allDates.length - 1] : null;

    // Statut actif : activité dans les 3 derniers jours
    const threeDaysAgo = new Date();
    threeDaysAgo.setDate(threeDaysAgo.getDate() - 3);
    const isActif = lastActivity && new Date(lastActivity) >= threeDaysAgo;

    return {
      id,
      name: data.name,
      total_questions: data.questions.length,
      questions_today: qToday,
      total_quiz: totalQuiz,
      quiz_correct: correctQuiz,
      quiz_incorrect: totalQuiz - correctQuiz,
      taux_reussite: tauxQuiz,
      quiz_today: quizToday,
      questions_by_day: qByDay,
      last_activity: lastActivity,
      is_actif: isActif
    };
  });

  // Trier par activité totale décroissante
  result.sort((a, b) => (b.total_questions + b.total_quiz) - (a.total_questions + a.total_quiz));
  res.json(result);
});

