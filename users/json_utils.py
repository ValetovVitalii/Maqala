import json
from datetime import datetime
from pathlib import Path

# users.json файлы manage.py қасында тұрады
BASE_DIR = Path(__file__).resolve().parent.parent
USERS_JSON = BASE_DIR / 'users.json'


def save_user_to_json(user):
    """Тіркелген пайдаланушыны users.json-ға сақтау"""
    # Бар файлды оқу
    users = []
    if USERS_JSON.exists():
        try:
            with open(USERS_JSON, 'r', encoding='utf-8') as f:
                users = json.load(f)
        except:
            users = []

    # Бұрын сақталған болса қайта жазбаймыз
    for u in users:
        if u.get('id') == user.id:
            return

    # Жаңа жазба қосу
    users.append({
        'id':            user.id,
        'username':      user.username,
        'email':         user.email,
        'registered_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    })

    with open(USERS_JSON, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)