# app.py — YOUR ORIGINAL BEAUTIFUL DASHBOARD + FULLY WORKING (Free tier 2025)
import os
import tweepy
import schedule
import time
import random
import re
from datetime import datetime
import json
from dotenv import load_dotenv
from flask import Flask, render_template_string, request, jsonify
import threading

load_dotenv()

# === CONFIG ===
API_KEY = os.getenv('API_KEY')
API_SECRET = os.getenv('API_SECRET')
ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
ACCESS_TOKEN_SECRET = os.getenv('ACCESS_TOKEN_SECRET')
BEARER_TOKEN = os.getenv('BEARER_TOKEN', '')

CONTENT_PLAN_FILE = 'career_posts_28_days_new.json'
SCHEDULE_FILE = 'schedule_times.json'
START_DATE_FILE = 'start_date.json'

# === AUTHENTICATION - FIXED FOR FREE TIER ===
try:
    client = tweepy.Client(
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_TOKEN_SECRET,
        bearer_token=BEARER_TOKEN or None,
        wait_on_rate_limit=True
    )
    me = client.get_me(user_fields=['username'])
    auth_status = {"success": True, "message": f"Authenticated as @{me.data.username}"}
except Exception as e:
    client = None
    auth_status = {"success": False, "message": f"Auth failed: {str(e)}"}

app = Flask(__name__)
scheduler_running = False
scheduler_thread = None
post_log = []

HASHTAGS = ["#CareerSupport", "#CVaudit", "#JobTips", "#Careerstack"]
CTAS = [
    "Reply 'AI' for a free career hack!",
    "DM 'AUDIT' for a 15-min AI resume review",
    "Join CareerStack waitlist → link in bio",
    "Tag a friend who needs this!",
    "What's your take? Drop it below"
]

# === FILE HELPERS ===
def load_json(file, default):
    try:
        with open(file, 'r', encoding='utf-8') as f:
            content = re.sub(r',\s*([\]}])', r'\1', f.read())
            return json.loads(content)
    except Exception as e: # Catch specific exception
        print(f"DEBUG: Error loading {file}: {e}. Returning default content.") # Added debug print
        save_json(file, default)
        return default

def save_json(file, data):
    with open(file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_content_plan(): return load_json(CONTENT_PLAN_FILE, {"1": ["Your first post"]})
def save_content_plan(d): save_json(CONTENT_PLAN_FILE, d)
def load_schedule_times(): return load_json(SCHEDULE_FILE, ["08:30", "10:00", "12:00", "15:00", "17:00", "19:00", "21:00"])
def save_schedule_times(t): save_json(SCHEDULE_FILE, t)
def load_campaign_settings(): return load_json(START_DATE_FILE, {})
def save_campaign_settings(start_date=None, num_runs=None):
    data = {}
    if start_date: data['start_date'] = start_date
    if num_runs is not None: data['num_runs'] = num_runs
    save_json(START_DATE_FILE, data)

def get_current_day_key():
    s = load_campaign_settings()
    if s.get('start_date'):
        try:
            start = datetime.strptime(s['start_date'], '%Y-%m-%d').date()
            days = (datetime.now().date() - start).days
            cycle = s.get('num_runs', 14)
            return str((days % cycle) + 1)
        except: pass
    return str((datetime.now().day - 1) % 14 + 1)

def get_days_remaining():
    s = load_campaign_settings()
    if not s.get('start_date') or not s.get('num_runs'): return None
    try:
        start = datetime.strptime(s['start_date'], '%Y-%m-%d').date()
        elapsed = (datetime.now().date() - start).days
        return max(0, s['num_runs'] - elapsed - 1)
    except: return None

# === POST TWEET - v2 ONLY (Free tier safe) ===
def post_tweet(text, add_extras=True):
    if not client:
        return {"success": False, "error": "API not authenticated"}
    try:
        t = text.strip()
        if add_extras:
            t += f"\n\n{random.choice(CTAS)}\n{random.choice(HASHTAGS)} {random.choice(HASHTAGS)}"
        if len(t) > 280: t = t[:275] + "…"
        resp = client.create_tweet(text=t)
        tid = resp.data['id']
        post_log.append({"time": datetime.now().strftime("%Y-%m-%d %H:%M"), "status": "success", "tweet_id": tid, "text": t[:90]+"…"})
        return {"success": True, "tweet_id": tid}
    except Exception as e:
        post_log.append({"time": datetime.now().strftime("%Y-%m-%d %H:%M"), "status": "error", "error": str(e)})
        return {"success": False, "error": str(e)}

# === SCHEDULER ===
def job(slot):
    day = get_current_day_key()
    posts = load_content_plan().get(day, [])
    if slot >= len(posts): return
    text = posts[slot] if isinstance(posts[slot], str) else posts[slot][0]
    result = post_tweet(text)
    print(f"[{datetime.now().strftime('%H:%M')}] Day {day} Slot {slot+1} → {'Success' if result['success'] else 'Failed'}")

def run_scheduler():
    schedule.clear()
    for i, t in enumerate(load_schedule_times()):
        schedule.every().day.at(t).do(job, i)
    print(f"\nScheduler STARTED | Day {get_current_day_key()} | {len(load_schedule_times())} posts/day\n")
    while scheduler_running:
        schedule.run_pending()
        time.sleep(30)

# === YOUR ORIGINAL HTML TEMPLATE (100% UNTOUCHED) ===
# === HTML TEMPLATE (same as before) ===
HTML_TEMPLATE = '''
<!DOCTYPE html><html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>X Auto-Poster Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica', 'Arial', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        .header {
            background: white;
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        .header h1 {
            color: #1d9bf0;
            font-size: 32px;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .header .subtitle { color: #657786; font-size: 16px; }
        .auth-banner {
            padding: 16px 20px;
            border-radius: 12px;
            margin-top: 20px;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .auth-banner.success { background: #d4edda; color: #155724; border: 2px solid #c3e6cb; }
        .auth-banner.error { background: #f8d7da; color: #721c24; border: 2px solid #f5c6cb; }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        .card {
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .card:hover { transform: translateY(-2px); box-shadow: 0 12px 45px rgba(0,0,0,0.15); }
        .card h2 { color: #0f1419; font-size: 20px; margin-bottom: 16px; display: flex; align-items: center; gap: 8px; }
        .status-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin-top: 16px; }
        .stat-box { background: #f7f9fa; padding: 16px; border-radius: 12px; border-left: 4px solid #1d9bf0; }
        .stat-label { color: #657786; font-size: 13px; margin-bottom: 6px; font-weight: 500; }
        .stat-value { color: #0f1419; font-size: 24px; font-weight: 700; }
        .status-badge { display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; border-radius: 20px; font-size: 14px; font-weight: 600; }
        .status-badge.running { background: #d4edda; color: #155724; }
        .status-badge.stopped { background: #f8d7da; color: #721c24; }
        .status-badge::before { content: '●'; font-size: 12px; }
        .button { background: #1d9bf0; color: white; border: none; padding: 12px 24px; border-radius: 24px; cursor: pointer; font-size: 15px; font-weight: 600; transition: all 0.2s; display: inline-flex; align-items: center; gap: 8px; }
        .button:hover { background: #1a8cd8; transform: scale(1.02); }
        .button:active { transform: scale(0.98); }
        .button.danger { background: #f4212e; }
        .button.danger:hover { background: #d91c28; }
        .button.secondary { background: #eff3f4; color: #0f1419; }
        .button.secondary:hover { background: #d7dbdc; }
        .button.success { background: #17bf63; }
        .button.success:hover { background: #14a556; }
        textarea { width: 100%; padding: 16px; border: 2px solid #e1e8ed; border-radius: 12px; font-family: 'SF Mono', 'Monaco', 'Courier New', monospace; font-size: 14px; resize: vertical; margin-bottom: 12px; transition: border-color 0.2s; }
        textarea:focus { outline: none; border-color: #1d9bf0; }
        input[type="text"], input[type="time"], input[type="date"], input[type="number"] { padding: 12px 16px; border: 2px solid #e1e8ed; border-radius: 12px; font-size: 15px; transition: border-color 0.2s; }
        input:focus { outline: none; border-color: #1d9bf0; }
        .char-count { color: #657786; font-size: 14px; margin-bottom: 12px; font-weight: 500; }
        .char-count.warning { color: #f4212e; }
        .flex-buttons { display: flex; gap: 12px; flex-wrap: wrap; }
        .time-slots { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 12px; margin-bottom: 20px; }
        .time-slot { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 16px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center; font-weight: 600; transition: transform 0.2s; }
        .time-slot:hover { transform: scale(1.05); }
        .time-slot .slot-num { background: rgba(255,255,255,0.3); padding: 4px 10px; border-radius: 12px; font-size: 12px; }
        .remove-btn { background: rgba(255,255,255,0.2); border: none; color: white; width: 24px; height: 24px; border-radius: 50%; cursor: pointer; font-size: 16px; display: flex; align-items: center; justify-content: center; transition: background 0.2s; }
        .remove-btn:hover { background: rgba(255,255,255,0.4); }
        .preview-box { background: #f7f9fa; padding: 20px; border-radius: 12px; margin-top: 16px; max-height: 400px; overflow-y: auto; }
        .preview-post { background: white; padding: 16px; margin-bottom: 12px; border-radius: 12px; border-left: 4px solid #1d9bf0; transition: transform 0.2s; }
        .preview-post:hover { transform: translateX(4px); }
        .preview-post .time { color: #1d9bf0; font-weight: 700; margin-bottom: 8px; font-size: 14px; }
        .preview-post .content { color: #0f1419; line-height: 1.5; }
        .log-entry { background: white; padding: 16px; margin-bottom: 12px; border-radius: 12px; border-left: 4px solid #e1e8ed; }
        .log-entry.success { border-left-color: #17bf63; }
        .log-entry.error { border-left-color: #f4212e; }
        .log-time { color: #657786; font-size: 12px; margin-bottom: 6px; }
        .log-content { color: #0f1419; margin-bottom: 6px; }
        .log-meta { font-size: 13px; font-weight: 600; }
        .log-meta.success { color: #17bf63; }
        .log-meta.error { color: #f4212e; }
        .input-group { margin-bottom: 16px; }
        .input-group label { display: block; color: #657786; font-size: 14px; font-weight: 600; margin-bottom: 8px; }
        .alert { padding: 16px; border-radius: 12px; margin-bottom: 16px; display: flex; align-items: center; gap: 12px; }
        .alert.info { background: #e7f5ff; color: #1971c2; border: 2px solid #a5d8ff; }
        .alert.warning { background: #fff3cd; color: #856404; border: 2px solid #ffeaa7; }
        @media (max-width: 768px) { .grid { grid-template-columns: 1fr; } .status-grid { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1> X Auto-Poster Dashboard</h1>
            <p class="subtitle">Using X API v2 (create_tweet)</p>
            <div class="auth-banner {{ 'success' if auth_success else 'error' }}">
                <span style="font-size: 20px;">{{ '✓' if auth_success else '✗' }}</span>
                <span>{{ auth_message }}</span>
            </div>
        </div>
        <div class="grid">
            <div class="card">
                <h2> Status Overview</h2>
                <div class="status-grid">
                    <div class="stat-box">
                        <div class="stat-label">Scheduler</div>
                        <div class="status-badge {{ 'running' if running else 'stopped' }}">{{ 'RUNNING' if running else 'STOPPED' }}</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Current Day</div>
                        <div class="stat-value">{{ current_day }}/{{ num_runs or 14 }}</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Posts Today</div>
                        <div class="stat-value">{{ day_posts|length }}</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Total Logged</div>
                        <div class="stat-value">{{ log_count }}</div>
                    </div>
                </div>
                {% if days_remaining is not none %}
                    {% if days_remaining > 0 %}
                    <div class="alert info" style="margin-top: 16px;">
                        <span style="font-size: 20px;"></span>
                        <span><strong>{{ days_remaining }}</strong> days remaining in campaign</span>
                    </div>
                    {% else %}
                    <div class="alert warning" style="margin-top: 16px;">
                        <span style="font-size: 20px;"></span>
                        <span>Campaign completed!</span>
                    </div>
                    {% endif %}
                {% endif %}
            </div>
            <div class="card">
                <h2> Quick Post</h2>
                <textarea id="quickPost" rows="5" placeholder="What's happening?"></textarea>
                <div class="char-count" id="charCountDisplay">Characters: <span id="charCount">0</span>/280</div>
                <div class="flex-buttons">
                    <button class="button" onclick="postNow(true)"> Post with Extras</button>
                    <button class="button secondary" onclick="postNow(false)"> Post Plain</button>
                </div>
            </div>
        </div>
        <div class="card">
            <h2> Campaign Settings</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; margin-bottom: 16px;">
                <div class="input-group">
                    <label>Start Date</label>
                    <input type="date" id="startDate" value="{{ start_date if start_date else '' }}" style="width: 100%;">
                </div>
                <div class="input-group">
                    <label>Number of Days</label>
                    <input type="number" id="numRuns" min="1" max="365" value="{{ num_runs or '' }}" placeholder="Leave empty for unlimited" style="width: 100%;">
                </div>
            </div>
            <div class="flex-buttons">
                <button class="button success" onclick="saveCampaignSettings()"> Save Settings</button>
                {% if start_date %}
                <button class="button secondary" onclick="clearCampaignSettings()"> Clear Settings</button>
                {% endif %}
            </div>
        </div>
        <div class="card">
            <h2> Posting Schedule (WAT)</h2>
            <div class="time-slots">
                {% for time in schedule_times %}
                <div class="time-slot">
                    <div>
                        <span class="slot-num">#{{ loop.index }}</span>
                        <span style="margin-left: 8px;">{{ time }}</span>
                    </div>
                    <button class="remove-btn" onclick="removeTime({{ loop.index0 }})">×</button>
                </div>
                {% endfor %}
            </div>
            <div style="display: flex; gap: 12px; align-items: center;">
                <input type="time" id="newTime" value="12:00">
                <button class="button secondary" onclick="addTime()"> Add Time Slot</button>
            </div>
        </div>
        <div class="card">
    <h2> Today's Schedule Preview (Day {{ current_day }}/{{ num_runs or 14 }})</h2>
    <div class="preview-box">
        {% if day_posts_for_template %}
            {% for i in range(min_preview_count) %}
            <div class="preview-post">
                <div class="time"> {{ schedule_times[i] }} WAT - Slot #{{ i + 1 }}</div>
                <div class="content">{{ day_posts_for_template[i][:150] }}{% if day_posts_for_template[i]|length > 150 %}...{% endif %}</div>
            </div>
            {% endfor %}
            {% if day_posts_for_template|length < schedule_times|length %}
            <div class="alert warning">
                <span style="font-size: 20px;"></span>
                <span>⚠️ {{ schedule_times|length }} time slots but only {{ day_posts_for_template|length }} posts available for Day {{ current_day }}</span>
            </div>
            {% endif %}
        {% else %}
        <p style="color: #657786; text-align: center; padding: 20px;">No posts scheduled for this day.</p>
        {% endif %}
    </div>
</div>
        <div class="card">
            <h2> Scheduler Controls</h2>
            <div class="flex-buttons">
                <button class="button success" onclick="startScheduler()"> Start Auto-Posting</button>
                <button class="button danger" onclick="stopScheduler()"> Stop Auto-Posting</button>
            </div>
        </div>
        <div class="card">
            <h2> Content Plan Editor</h2>
            <div class="alert info">
                <span style="font-size: 20px;"></span>
                <span>Format: <code>{"1": ["post 1", "post 2"], "2": [...]}</code></span>
            </div>
            <textarea id="contentPlan" rows="12">{{ content_plan }}</textarea>
            <button class="button" onclick="saveContentPlan()"> Save Content Plan</button>
        </div>
        <div class="card">
            <h2> Recent Posts</h2>
            <div style="max-height: 500px; overflow-y: auto;">
                {% if post_log %}
                    {% for entry in post_log[-10:][::-1] %}
                    <div class="log-entry {{ entry.status }}">
                        <div class="log-time">{{ entry.time }}</div>
                        <div class="log-content">{{ entry.text }}</div>
                        {% if entry.status == 'success' %}
                        <div class="log-meta success">✓ Tweet ID: {{ entry.tweet_id }}</div>
                        {% else %}
                        <div class="log-meta error">✗ {{ entry.error }}</div>
                        {% endif %}
                    </div>
                    {% endfor %}
                {% else %}
                <p style="color: #657786; text-align: center; padding: 40px;">No posts logged yet.</p>
                {% endif %}
            </div>
        </div>
    </div>
<script>
    document.getElementById('quickPost').addEventListener('input', function () {
        const count = this.value.length;
        document.getElementById('charCount').textContent = count;
        const display = document.getElementById('charCountDisplay');
        if (count > 280) { display.classList.add('warning'); } else { display.classList.remove('warning'); }
    });
    async function postNow(addExtras) {
        const text = quickPost.value.trim();
        if (!text) return alert(' Please type something first.');
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = ' Posting...';
        const response = await fetch('/post', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ text, add_extras: addExtras }) });
        const result = await response.json();
        btn.disabled = false;
        btn.textContent = addExtras ? ' Post with Extras' : ' Post Plain';
        if (result.success) { alert(' Posted successfully!'); quickPost.value = ''; document.getElementById('charCount').textContent = '0'; location.reload(); } else { alert(' Error: ' + result.error); }
    }
    async function addTime() {
        const t = newTime.value;
        if (!t) return alert(' Please pick a time first.');
        const res = await fetch('/add-time', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ time: t }) });
        const result = await res.json();
        if (result.success) { alert(' Time slot added!'); location.reload(); } else { alert(' ' + result.message); }
    }
    async function removeTime(i) {
        if (!confirm('Remove this time slot?')) return;
        const res = await fetch('/remove-time', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ index: i }) });
        const result = await res.json();
        if (result.success) { alert(' Time slot removed!'); location.reload(); } else { alert(' ' + result.message); }
    }
    async function saveContentPlan() {
        try { JSON.parse(contentPlan.value); } catch (e) { return alert(' Invalid JSON: ' + e.message); }
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = ' Saving...';
        const res = await fetch('/save-content', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ content: contentPlan.value }) });
        const result = await res.json();
        btn.disabled = false;
        btn.textContent = ' Save Content Plan';
        if (result.success) { alert(' Content plan saved!'); location.reload(); } else { alert(' Error: ' + result.error); }
    }
    async function startScheduler() {
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = ' Starting...';
        const res = await fetch('/start-scheduler', { method: 'POST' });
        const result = await res.json();
        btn.disabled = false;
        btn.textContent = ' Start Auto-Posting';
        alert(result.message);
        if (result.success) location.reload();
    }
    async function stopScheduler() {
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = ' Stopping...';
        const res = await fetch('/stop-scheduler', { method: 'POST' });
        const result = await res.json();
        btn.disabled = false;
        btn.textContent = ' Stop Auto-Posting';
        alert(result.message);
        if (result.success) location.reload();
    }
    async function saveCampaignSettings() {
        const date = startDate.value;
        const n = numRuns.value;
        if (!date) return alert(' Please choose a start date.');
        const payload = { start_date: date, num_runs: n ? parseInt(n) : null };
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = ' Saving...';
        const res = await fetch('/set-campaign-settings', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload) });
        const result = await res.json();
        btn.disabled = false;
        btn.textContent = ' Save Settings';
        if (result.success) { alert(' Campaign settings saved!'); location.reload(); } else { alert(' ' + result.error); }
    }
    async function clearCampaignSettings() {
        if (!confirm('Clear all campaign settings?')) return;
        const res = await fetch('/clear-campaign-settings', { method: 'POST' });
        const result = await res.json();
        if (result.success) { alert(' Settings cleared.'); location.reload(); } else { alert(' Error: ' + result.error); }
    }
</script>
</body>
</html>
'''



# === ALL ROUTES (now complete) ===
@app.route('/')
def index():
    settings = load_campaign_settings()
    day = get_current_day_key()
    
    # Load the raw posts for this day
    day_posts_raw = load_content_plan().get(day, [])
    
    # Extract just the post text for display in the preview
    # Handle both string posts and list posts (with metadata)
    day_posts_for_template = [p[0] if isinstance(p, list) else p for p in day_posts_raw]
    
    schedule_times_list = load_schedule_times()
    
    # Calculate how many preview slots to show (min of schedule slots and available posts)
    min_preview_count = min(len(schedule_times_list), len(day_posts_for_template))

    return render_template_string(HTML_TEMPLATE, **{
        "auth_success": auth_status["success"],
        "auth_message": auth_status["message"],
        "running": scheduler_running,
        "current_day": day,
        "num_runs": settings.get("num_runs", 14),
        "day_posts": day_posts_for_template,
        "schedule_times": schedule_times_list,
        "post_log": post_log[-20:][::-1],
        "log_count": len(post_log),
        "content_plan": json.dumps(load_content_plan(), indent=2),
        "start_date": settings.get("start_date", ""),
        "days_remaining": get_days_remaining(),
        "min_preview_count": min_preview_count,
        "day_posts_for_template": day_posts_for_template  # Add this explicitly
    })

@app.route('/post', methods=['POST'])
def post(): 
    data = request.get_json()
    return jsonify(post_tweet(data.get('text', ''), data.get('add_extras', True)))

@app.route('/save-content', methods=['POST'])
def save_content():
    try:
        content = re.sub(r',\s*([\]}])', r'\1', request.json['content'])
        plan = json.loads(content)
        save_content_plan(plan)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/start-scheduler', methods=['POST'])
def start_scheduler_route():
    global scheduler_running, scheduler_thread
    if scheduler_running: return jsonify({"success": False, "message": "Already running"})
    if not client: return jsonify({"success": False, "message": "Not authenticated"})
    scheduler_running = True
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    return jsonify({"success": True, "message": "Started"})

@app.route('/stop-scheduler', methods=['POST'])
def stop_scheduler_route():
    global scheduler_running
    scheduler_running = False
    schedule.clear()
    return jsonify({"success": True, "message": "Stopped"})

@app.route('/add-time', methods=['POST'])
def add_time():
    t = request.json['time']
    times = load_schedule_times()
    if t not in times:
        times.append(t)
        times.sort()
        save_schedule_times(times)
    return jsonify({"success": True})

@app.route('/remove-time', methods=['POST'])
def remove_time():
    i = request.json['index']
    times = load_schedule_times()
    if 0 <= i < len(times):
        times.pop(i)
        save_schedule_times(times)
    return jsonify({"success": True})

@app.route('/set-campaign-settings', methods=['POST'])
def set_campaign_settings():
    data = request.json
    save_campaign_settings(data.get("start_date"), data.get("num_runs"))
    return jsonify({"success": True})

@app.route('/clear-campaign-settings', methods=['POST'])
def clear_campaign_settings():
    if os.path.exists(START_DATE_FILE):
        os.remove(START_DATE_FILE)
    return jsonify({"success": True})

# === START ===
if __name__ == "__main__":
    print("YOUR X Auto-Poster Starting...")
    print(auth_status["message"])
    if not auth_status["success"]:
        print("\nRun: python generate_tokens.py first!")
    app.run(host='0.0.0.0', port=5006, debug=False, use_reloader=False)