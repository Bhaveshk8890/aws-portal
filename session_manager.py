"""Session management and audit logging"""
import json
from datetime import datetime, timedelta
from pathlib import Path

SESSION_FILE = Path("session_history.json")
FAVORITES_FILE = Path("favorites.json")

def load_json_file(filepath):
    if filepath.exists():
        with open(filepath, 'r') as f:
            return json.load(f)
    return []

def save_json_file(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def log_session(client_key, account_name, action="login", user="admin"):
    """Log session activity"""
    history = load_json_file(SESSION_FILE)
    history.append({
        "timestamp": datetime.now().isoformat(),
        "client_key": client_key,
        "account_name": account_name,
        "action": action,
        "user": user
    })
    # Keep only last 100 entries
    save_json_file(SESSION_FILE, history[-100:])

def get_session_history(limit=20):
    """Get recent session history"""
    history = load_json_file(SESSION_FILE)
    return history[-limit:][::-1]

def get_recent_accounts(limit=5):
    """Get recently accessed accounts"""
    history = load_json_file(SESSION_FILE)
    recent = []
    seen = set()
    for entry in reversed(history):
        if entry['action'] == 'login' and entry['client_key'] not in seen:
            recent.append(entry['client_key'])
            seen.add(entry['client_key'])
            if len(recent) >= limit:
                break
    return recent

def toggle_favorite(client_key):
    """Add or remove account from favorites"""
    favorites = load_json_file(FAVORITES_FILE)
    if client_key in favorites:
        favorites.remove(client_key)
    else:
        favorites.append(client_key)
    save_json_file(FAVORITES_FILE, favorites)
    return favorites

def get_favorites():
    """Get favorite accounts"""
    return load_json_file(FAVORITES_FILE)

def calculate_expiry(expiration_time):
    """Calculate time until expiration"""
    if isinstance(expiration_time, str):
        expiration_time = datetime.fromisoformat(expiration_time.replace('Z', '+00:00'))
    now = datetime.now(expiration_time.tzinfo)
    delta = expiration_time - now
    return int(delta.total_seconds())
