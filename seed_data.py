"""
Portfolio Seed Data — B.L Santhosh Sakthi
Run AFTER: python manage.py migrate
Usage:     python seed_data.py
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from django.contrib.auth.models import User
from main.models import Skill, Project, Experience

print("\n🚀 Seeding Portfolio Data for B.L Santhosh Sakthi...\n")

# ── Admin ─────────────────────────────────────────────────────
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@portfolio.com', 'admin123')
    print("✅ Admin  →  admin / admin123")

# ── Skills ────────────────────────────────────────────────────
Skill.objects.all().delete()
skills = [
    # Languages
    ('Python',      'language', 90, '🐍', 1),
    ('JavaScript',  'language', 75, '💛', 2),
    ('HTML5',       'language', 92, '🌐', 3),
    ('CSS3',        'language', 88, '🎨', 4),
    ('SQL',         'language', 78, '🗄️', 5),
    # Frameworks
    ('Django',      'framework', 88, '⚡', 6),
    ('Bootstrap',   'framework', 85, '🔷', 7),
    # Databases
    ('SQLite',      'database', 85, '💾', 8),
    ('MySQL',       'database', 72, '🐬', 9),
    # Tools
    ('Git',         'tool', 80, '🔧', 10),
    ('GitHub',      'tool', 82, '🐙', 11),
    ('VS Code',     'tool', 90, '💻', 12),
    ('Linux',       'tool', 70, '🐧', 13),
    ('Postman',     'tool', 75, '📮', 14),
]
for name, cat, prof, icon, order in skills:
    Skill.objects.create(name=name, category=cat, proficiency=prof, icon=icon, order=order)
print(f"✅ {len(skills)} Skills added")

# ── Projects ──────────────────────────────────────────────────
Project.objects.all().delete()
projects = [
    {
        'title': 'MedCare HMS — AI Hospital Management',
        'description': 'Full-featured hospital management system with AI symptom checker, appointment booking, digital prescriptions, bed management, and auto billing. Built with 3 user roles: Admin, Doctor, Patient.',
        'tech_stack': 'Python, Django, SQLite, HTML, CSS, JavaScript, AI',
        'image_emoji': '🏥', 'category': 'ai', 'is_featured': True, 'order': 1,
        'github_url': '', 'live_url': '',
    },
    {
        'title': 'NexusAI — Advanced AI Assistant',
        'description': 'ChatGPT-level AI assistant for students and professionals. Voice input/output, code assistance, interview prep, resume help, subject expert mode, and deep dive analysis.',
        'tech_stack': 'Python, Django, NLP, Web Speech API, JavaScript',
        'image_emoji': '🤖', 'category': 'ai', 'is_featured': True, 'order': 2,
        'github_url': '', 'live_url': '',
    },
    {
        'title': 'EduBridge — Adaptive Learning System',
        'description': 'Smart learning platform for school students (Grades 6-12) with adaptive quiz difficulty, progress tracking, badges, leaderboard, and subject-wise performance analytics.',
        'tech_stack': 'Python, Django, SQLite, HTML, CSS, JavaScript',
        'image_emoji': '🎓', 'category': 'web', 'is_featured': True, 'order': 3,
        'github_url': '', 'live_url': '',
    },
    {
        'title': 'StudyBot AI — Voice Study Assistant',
        'description': 'AI voice study assistant with mic input, text-to-speech, smart subject replies across Math, Science, English, and CS. Features notes, quick quizzes, and futuristic robot UI.',
        'tech_stack': 'Python, Django, Web Speech API, JavaScript, AI',
        'image_emoji': '🎤', 'category': 'ai', 'is_featured': False, 'order': 4,
        'github_url': '', 'live_url': '',
    },
    {
        'title': 'Portfolio Website',
        'description': 'This very portfolio — a clean, professional Django-powered portfolio website with dynamic content management, contact form, smooth animations, and fully responsive design.',
        'tech_stack': 'Python, Django, HTML5, CSS3, JavaScript',
        'image_emoji': '🌐', 'category': 'web', 'is_featured': False, 'order': 5,
        'github_url': '', 'live_url': '',
    },
]
for p in projects:
    Project.objects.create(**p)
print(f"✅ {len(projects)} Projects added")

# ── Education ─────────────────────────────────────────────────
Experience.objects.all().delete()
experiences = [
    {
        'title': 'B.E / B.Tech — Computer Science & Engineering',
        'organization': 'NMS S.Vellaichamy Nadar College · Madurai Kamaraj University',
        'duration': '2021 — 2025',
        'description': 'Pursuing Computer Science with focus on Python, Django, Web Development, DBMS, Data Structures, and Software Engineering. Built multiple real-world projects.',
        'exp_type': 'education', 'icon': '🎓', 'order': 1,
    },
    {
        'title': 'Higher Secondary (12th) — Computer Science',
        'organization': 'Tamil Nadu State Board',
        'duration': '2019 — 2021',
        'description': 'Completed 12th with Computer Science, which ignited passion for programming and problem solving.',
        'exp_type': 'education', 'icon': '🏫', 'order': 2,
    },
    {
        'title': 'Python Full Stack Development',
        'organization': 'Self-Learning + Project-Based',
        'duration': '2022 — Present',
        'description': 'Built 5+ Django applications including hospital systems, AI assistants, and learning platforms. Continuously improving Python and Django skills.',
        'exp_type': 'certification', 'icon': '🐍', 'order': 1,
    },
    {
        'title': 'Responsive Web Design',
        'organization': 'freeCodeCamp',
        'duration': '2022',
        'description': 'Completed HTML5, CSS3, Flexbox, Grid and responsive design certification.',
        'exp_type': 'certification', 'icon': '🌐', 'order': 2,
    },
    {
        'title': 'JavaScript Algorithms & Data Structures',
        'organization': 'freeCodeCamp',
        'duration': '2023',
        'description': 'Completed JavaScript fundamentals, ES6+, DOM manipulation, and algorithms certification.',
        'exp_type': 'certification', 'icon': '💛', 'order': 3,
    },
]
for exp in experiences:
    Experience.objects.create(**exp)
print(f"✅ {len(experiences)} Education/Cert records added")

print("""
╔══════════════════════════════════════════════════╗
║   🌐 Portfolio — B.L Santhosh Sakthi             ║
╠══════════════════════════════════════════════════╣
║  Site  →  http://127.0.0.1:8000/                 ║
║  Admin →  http://127.0.0.1:8000/admin/           ║
║  Login →  admin / admin123                       ║
╚══════════════════════════════════════════════════╝
Tip: Edit content via Admin Panel anytime!
""")
