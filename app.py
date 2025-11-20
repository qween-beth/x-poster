import os
os.environ['REQUESTS_CA_BUNDLE'] = ''
import tweepy
import schedule
import time
import random
from datetime import datetime, timedelta
import json
import os
from dotenv import load_dotenv
from flask import Flask, render_template_string, request, jsonify
import threading


# Load API keys from .env
load_dotenv()

# === CONFIG ===
API_KEY = os.getenv('API_KEY')
API_SECRET = os.getenv('API_SECRET')
ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
ACCESS_TOKEN_SECRET = os.getenv('ACCESS_TOKEN_SECRET')
BEARER_TOKEN = os.getenv('BEARER_TOKEN')

# Content plan file path
CONTENT_PLAN_FILE = os.getenv('CONTENT_PLAN_FILE', 'my_posts.json')
SCHEDULE_FILE = 'schedule_times.json'
START_DATE_FILE = 'start_date.json'

# Authenticate with both API v1.1 and v2
try:
    # v2 Client for reading
    client_v2 = tweepy.Client(
        bearer_token=BEARER_TOKEN,
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_TOKEN_SECRET
    )
    
    # v1.1 API for posting (more reliable)
    auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
    api_v1 = tweepy.API(auth)
    
    # Test authentication
    api_v1.verify_credentials()
    auth_status = {"success": True, "message": "✓ Authentication successful"}
except Exception as e:
    auth_status = {"success": False, "message": f"✗ Authentication failed: {str(e)}"}
    api_v1 = None
    client_v2 = None

# === FLASK APP ===
app = Flask(__name__)

# Global state
scheduler_running = False
scheduler_thread = None
post_log = []

# === HASHTAGS & CTAs ===
HASHTAGS = ["#CareerSupport", "#CVaudit", "#JobTips", "#Careerstack"]
CTAS = [
    "Reply 'AI' for a free career hack!",
    "DM 'AUDIT' for a 15-min AI resume review",
    "Join CareerStack waitlist → link in bio",
    "Tag a friend who needs this!",
    "What's your take? Drop it below 👇"
]

# === SCHEDULE TIMES ===
def load_schedule_times():
    """Load posting times from file"""
    try:
        with open(SCHEDULE_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        default_times = ["08:00", "10:00", "12:00", "15:00", "17:00", "19:00", "21:00"]
        save_schedule_times(default_times)
        return default_times

def save_schedule_times(times):
    """Save posting times to file"""
    with open(SCHEDULE_FILE, 'w') as f:
        json.dump(times, f, indent=2)

# === START DATE MANAGEMENT ===
def load_campaign_settings():
    """Load campaign settings (start date and number of runs)"""
    try:
        with open(START_DATE_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_campaign_settings(start_date, num_runs):
    """Save campaign settings"""
    with open(START_DATE_FILE, 'w') as f:
        json.dump({
            'start_date': start_date,
            'num_runs': num_runs
        }, f, indent=2)

# === LOAD CONTENT PLAN ===
def load_content_plan():
    """Load content plan from JSON file"""
    try:
        with open(CONTENT_PLAN_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
            import re
            content = re.sub(r',(\s*[}\]])', r'\1', content)
            plan = json.loads(content)
        return plan
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        return {"error": str(e)}

def save_content_plan(plan):
    """Save content plan to JSON file"""
    with open(CONTENT_PLAN_FILE, 'w', encoding='utf-8') as f:
        json.dump(plan, f, indent=2, ensure_ascii=False)

def get_current_day_key():
    """Calculate which day (1-14) we're on based on start date"""
    settings = load_campaign_settings()
    start_date_str = settings.get('start_date')
    
    if start_date_str:
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
            days_since_start = (datetime.now() - start_date).days
            day_key = str((days_since_start % 14) + 1)
            return day_key
        except ValueError:
            pass
    
    # Fallback: use day of month
    today = datetime.now().day
    day_key = str(((today - 1) % 14) + 1)
    return day_key

def get_days_remaining():
    """Calculate how many days left in campaign"""
    settings = load_campaign_settings()
    start_date_str = settings.get('start_date')
    num_runs = settings.get('num_runs')
    
    if not start_date_str or not num_runs:
        return None
    
    try:
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
        days_elapsed = (datetime.now() - start_date).days
        days_remaining = num_runs - days_elapsed
        return max(0, days_remaining)
    except ValueError:
        return None

def is_campaign_active():
    """Check if campaign should still be running"""
    days_remaining = get_days_remaining()
    if days_remaining is None:
        return True
    return days_remaining > 0

# === POSTING FUNCTION ===
def post_tweet(text, add_extras=True):
    """Post a single tweet using API v1.1"""
    if not api_v1:
        return {"success": False, "error": "API not authenticated. Check your credentials."}
    
    try:
        if add_extras:
            text += f"\n\n{random.choice(CTAS)}"
            text += f" {random.choice(HASHTAGS)} {random.choice(HASHTAGS)}"
        
        if len(text) > 280:
            text = text[:275] + "..."
        
        # Use API v1.1 for posting
        status = api_v1.update_status(text)
        
        log_entry = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "success",
            "tweet_id": status.id_str,
            "text": text[:100] + ("..." if len(text) > 100 else "")
        }
        post_log.append(log_entry)
        return {"success": True, "tweet_id": status.id_str}
    except tweepy.TweepyException as e:
        error_msg = str(e)
        log_entry = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "error",
            "error": error_msg,
            "text": text[:100] + ("..." if len(text) > 100 else "")
        }
        post_log.append(log_entry)
        return {"success": False, "error": error_msg}

# === SCHEDULER ===
def scheduled_post_job(post_index):
    """This runs at each scheduled time - posts the correct content for TODAY"""
    if not is_campaign_active():
        print(f"🛑 Campaign ended. Days remaining: 0")
        global scheduler_running
        scheduler_running = False
        schedule.clear()
        return
    
    day_key = get_current_day_key()
    content_plan = load_content_plan()
    
    posts = content_plan.get(day_key, [])
    
    if post_index >= len(posts):
        print(f"⚠️  No post #{post_index + 1} available for Day {day_key}")
        return
    
    post_data = posts[post_index]
    text = post_data[0] if isinstance(post_data, list) else post_data
    
    days_remaining = get_days_remaining()
    remaining_info = f" ({days_remaining} days left)" if days_remaining is not None else ""
    
    print(f"📤 Posting Day {day_key}, Slot {post_index + 1}{remaining_info}: {text[:50]}...")
    post_tweet(text, add_extras=True)

def run_scheduler():
    """Run the scheduler in background"""
    global scheduler_running
    
    schedule.clear()
    
    post_times = load_schedule_times()
    
    for i, post_time in enumerate(post_times):
        schedule.every().day.at(post_time).do(scheduled_post_job, i)
        print(f"✅ Scheduled slot {i + 1} at {post_time}")
    
    print(f"\n🎯 Scheduler logic:")
    print(f"   - Current day: {get_current_day_key()}/14")
    print(f"   - Time slots: {len(post_times)}")
    print(f"   - Each time posts: content_plan['{get_current_day_key()}'][slot_index]\n")
    
    while scheduler_running:
        schedule.run_pending()
        time.sleep(30)

# === IMPROVED HTML TEMPLATE ===
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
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
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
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
        
        .header .subtitle {
            color: #657786;
            font-size: 16px;
        }
        
        .auth-banner {
            padding: 16px 20px;
            border-radius: 12px;
            margin-top: 20px;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        
        .auth-banner.success {
            background: #d4edda;
            color: #155724;
            border: 2px solid #c3e6cb;
        }
        
        .auth-banner.error {
            background: #f8d7da;
            color: #721c24;
            border: 2px solid #f5c6cb;
        }
        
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
        
        .card:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 45px rgba(0,0,0,0.15);
        }
        
        .card h2 {
            color: #0f1419;
            font-size: 20px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .status-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 16px;
            margin-top: 16px;
        }
        
        .stat-box {
            background: #f7f9fa;
            padding: 16px;
            border-radius: 12px;
            border-left: 4px solid #1d9bf0;
        }
        
        .stat-label {
            color: #657786;
            font-size: 13px;
            margin-bottom: 6px;
            font-weight: 500;
        }
        
        .stat-value {
            color: #0f1419;
            font-size: 24px;
            font-weight: 700;
        }
        
        .status-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: 600;
        }
        
        .status-badge.running {
            background: #d4edda;
            color: #155724;
        }
        
        .status-badge.stopped {
            background: #f8d7da;
            color: #721c24;
        }
        
        .status-badge::before {
            content: '●';
            font-size: 12px;
        }
        
        .button {
            background: #1d9bf0;
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 24px;
            cursor: pointer;
            font-size: 15px;
            font-weight: 600;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .button:hover {
            background: #1a8cd8;
            transform: scale(1.02);
        }
        
        .button:active {
            transform: scale(0.98);
        }
        
        .button.danger {
            background: #f4212e;
        }
        
        .button.danger:hover {
            background: #d91c28;
        }
        
        .button.secondary {
            background: #eff3f4;
            color: #0f1419;
        }
        
        .button.secondary:hover {
            background: #d7dbdc;
        }
        
        .button.success {
            background: #17bf63;
        }
        
        .button.success:hover {
            background: #14a556;
        }
        
        textarea {
            width: 100%;
            padding: 16px;
            border: 2px solid #e1e8ed;
            border-radius: 12px;
            font-family: 'SF Mono', 'Monaco', 'Courier New', monospace;
            font-size: 14px;
            resize: vertical;
            margin-bottom: 12px;
            transition: border-color 0.2s;
        }
        
        textarea:focus {
            outline: none;
            border-color: #1d9bf0;
        }
        
        input[type="text"], input[type="time"], input[type="date"], input[type="number"] {
            padding: 12px 16px;
            border: 2px solid #e1e8ed;
            border-radius: 12px;
            font-size: 15px;
            transition: border-color 0.2s;
        }
        
        input:focus {
            outline: none;
            border-color: #1d9bf0;
        }
        
        .char-count {
            color: #657786;
            font-size: 14px;
            margin-bottom: 12px;
            font-weight: 500;
        }
        
        .char-count.warning {
            color: #f4212e;
        }
        
        .flex-buttons {
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
        }
        
        .time-slots {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
            gap: 12px;
            margin-bottom: 20px;
        }
        
        .time-slot {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 16px;
            border-radius: 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 600;
            transition: transform 0.2s;
        }
        
        .time-slot:hover {
            transform: scale(1.05);
        }
        
        .time-slot .slot-num {
            background: rgba(255,255,255,0.3);
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
        }
        
        .remove-btn {
            background: rgba(255,255,255,0.2);
            border: none;
            color: white;
            width: 24px;
            height: 24px;
            border-radius: 50%;
            cursor: pointer;
            font-size: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: background 0.2s;
        }
        
        .remove-btn:hover {
            background: rgba(255,255,255,0.4);
        }
        
        .preview-box {
            background: #f7f9fa;
            padding: 20px;
            border-radius: 12px;
            margin-top: 16px;
            max-height: 400px;
            overflow-y: auto;
        }
        
        .preview-post {
            background: white;
            padding: 16px;
            margin-bottom: 12px;
            border-radius: 12px;
            border-left: 4px solid #1d9bf0;
            transition: transform 0.2s;
        }
        
        .preview-post:hover {
            transform: translateX(4px);
        }
        
        .preview-post .time {
            color: #1d9bf0;
            font-weight: 700;
            margin-bottom: 8px;
            font-size: 14px;
        }
        
        .preview-post .content {
            color: #0f1419;
            line-height: 1.5;
        }
        
        .log-entry {
            background: white;
            padding: 16px;
            margin-bottom: 12px;
            border-radius: 12px;
            border-left: 4px solid #e1e8ed;
        }
        
        .log-entry.success {
            border-left-color: #17bf63;
        }
        
        .log-entry.error {
            border-left-color: #f4212e;
        }
        
        .log-time {
            color: #657786;
            font-size: 12px;
            margin-bottom: 6px;
        }
        
        .log-content {
            color: #0f1419;
            margin-bottom: 6px;
        }
        
        .log-meta {
            font-size: 13px;
            font-weight: 600;
        }
        
        .log-meta.success {
            color: #17bf63;
        }
        
        .log-meta.error {
            color: #f4212e;
        }
        
        .input-group {
            margin-bottom: 16px;
        }
        
        .input-group label {
            display: block;
            color: #657786;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 8px;
        }
        
        .alert {
            padding: 16px;
            border-radius: 12px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        
        .alert.info {
            background: #e7f5ff;
            color: #1971c2;
            border: 2px solid #a5d8ff;
        }
        
        .alert.warning {
            background: #fff3cd;
            color: #856404;
            border: 2px solid #ffeaa7;
        }
        
        @media (max-width: 768px) {
            .grid {
                grid-template-columns: 1fr;
            }
            
            .status-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🐦 X Auto-Poster Dashboard</h1>
            <p class="subtitle">Automated Twitter posting made simple</p>
            
            <div class="auth-banner {{ 'success' if auth_success else 'error' }}">
                <span style="font-size: 20px;">{{ '✓' if auth_success else '✗' }}</span>
                <span>{{ auth_message }}</span>
            </div>
        </div>

        <!-- Status Cards -->
        <div class="grid">
            <!-- Status Overview -->
            <div class="card">
                <h2>📊 Status Overview</h2>
                <div class="status-grid">
                    <div class="stat-box">
                        <div class="stat-label">Scheduler</div>
                        <div class="status-badge {{ 'running' if running else 'stopped' }}">
                            {{ 'RUNNING' if running else 'STOPPED' }}
                        </div>
                    </div>
                    
                    <div class="stat-box">
                        <div class="stat-label">Current Day</div>
                        <div class="stat-value">{{ current_day }}/14</div>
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
                        <span style="font-size: 20px;">⏳</span>
                        <span><strong>{{ days_remaining }}</strong> days remaining in campaign</span>
                    </div>
                    {% else %}
                    <div class="alert warning" style="margin-top: 16px;">
                        <span style="font-size: 20px;">🏁</span>
                        <span>Campaign completed!</span>
                    </div>
                    {% endif %}
                {% endif %}
            </div>

            <!-- Quick Post -->
            <div class="card">
                <h2>✍️ Quick Post</h2>
                <textarea id="quickPost" rows="5" placeholder="What's happening?"></textarea>
                <div class="char-count" id="charCountDisplay">Characters: <span id="charCount">0</span>/280</div>
                <div class="flex-buttons">
                    <button class="button" onclick="postNow(true)">🚀 Post with Extras</button>
                    <button class="button secondary" onclick="postNow(false)">📝 Post Plain</button>
                </div>
            </div>
        </div>

        <!-- Campaign Settings -->
        <div class="card">
            <h2>📅 Campaign Settings</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; margin-bottom: 16px;">
                <div class="input-group">
                    <label>Start Date</label>
                    <input type="date" id="startDate" value="{{ start_date if start_date else '' }}" style="width: 100%;">
                </div>
                
                <div class="input-group">
                    <label>Number of Days</label>
                    <input type="number" id="numRuns" min="1" max="365" value="{{ num_runs or '' }}" 
                           placeholder="Leave empty for unlimited" style="width: 100%;">
                </div>
            </div>
            
            <div class="flex-buttons">
                <button class="button success" onclick="saveCampaignSettings()">💾 Save Settings</button>
                {% if start_date %}
                <button class="button secondary" onclick="clearCampaignSettings()">🗑️ Clear Settings</button>
                {% endif %}
            </div>
        </div>

        <!-- Posting Times -->
        <div class="card">
            <h2>⏰ Posting Schedule (WAT)</h2>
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
                <button class="button secondary" onclick="addTime()">➕ Add Time Slot</button>
            </div>
        </div>

        <!-- Today's Preview -->
        <div class="card">
            <h2>📋 Today's Schedule Preview (Day {{ current_day }})</h2>
            <div class="preview-box">
                {% if day_posts %}
                    {% for i in range(min(schedule_times|length, day_posts|length)) %}
                    <div class="preview-post">
                        <div class="time">🕐 {{ schedule_times[i] }} WAT - Slot #{{ i + 1 }}</div>
                        <div class="content">{{ day_posts[i] }}</div>
                    </div>
                    {% endfor %}
                    
                    {% if day_posts|length < schedule_times|length %}
                    <div class="alert warning">
                        <span style="font-size: 20px;">⚠️</span>
                        <span>{{ schedule_times|length }} time slots but only {{ day_posts|length }} posts available</span>
                    </div>
                    {% endif %}
                {% else %}
                <p style="color: #657786; text-align: center; padding: 20px;">No posts scheduled for this day.</p>
                {% endif %}
            </div>
        </div>

        <!-- Scheduler Controls -->
        <div class="card">
            <h2>🎮 Scheduler Controls</h2>
            <div class="flex-buttons">
                <button class="button success" onclick="startScheduler()">▶️ Start Auto-Posting</button>
                <button class="button danger" onclick="stopScheduler()">⏹️ Stop Auto-Posting</button>
            </div>
        </div>

        <!-- Content Plan Editor -->
        <div class="card">
            <h2>📝 Content Plan Editor</h2>
            <div class="alert info">
                <span style="font-size: 20px;">💡</span>
                <span>Format: <code>{"1": ["post 1", "post 2"], "2": [...]}</code></span>
            </div>
            <textarea id="contentPlan" rows="12">{{ content_plan }}</textarea>
            <button class="button" onclick="saveContentPlan()">💾 Save Content Plan</button>
        </div>

        <!-- Recent Logs -->
        <div class="card">
            <h2>📜 Recent Posts</h2>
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
    // Character counter with warning
    document.getElementById('quickPost').addEventListener('input', function () {
        const count = this.value.length;
        document.getElementById('charCount').textContent = count;
        const display = document.getElementById('charCountDisplay');
        
        if (count > 280) {
            display.classList.add('warning');
        } else {
            display.classList.remove('warning');
        }
    });

    async function postNow(addExtras) {
        const text = quickPost.value.trim();
        if (!text) return alert('❌ Please type something first.');

        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '⏳ Posting...';

        const response = await fetch('/post', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ text, add_extras: addExtras })
        });

        const result = await response.json();
        
        btn.disabled = false;
        btn.textContent = addExtras ? '🚀 Post with Extras' : '📝 Post Plain';
        
        if (result.success) {
            alert('✅ Posted successfully!');
            quickPost.value = '';
            document.getElementById('charCount').textContent = '0';
            location.reload();
        } else {
            alert('❌ Error: ' + result.error);
        }
    }

    async function addTime() {
        const t = newTime.value;
        if (!t) return alert('❌ Please pick a time first.');

        const res = await fetch('/add-time', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ time: t })
        });

        const result = await res.json();
        
        if (result.success) {
            alert('✅ Time slot added!');
            location.reload();
        } else {
            alert('❌ ' + result.message);
        }
    }

    async function removeTime(i) {
        if (!confirm('Remove this time slot?')) return;

        const res = await fetch('/remove-time', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ index: i })
        });

        const result = await res.json();
        
        if (result.success) {
            alert('✅ Time slot removed!');
            location.reload();
        } else {
            alert('❌ ' + result.message);
        }
    }

    async function saveContentPlan() {
        try {
            JSON.parse(contentPlan.value);
        } catch (e) {
            return alert('❌ Invalid JSON: ' + e.message);
        }

        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '⏳ Saving...';

        const res = await fetch('/save-content', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ content: contentPlan.value })
        });

        const result = await res.json();
        
        btn.disabled = false;
        btn.textContent = '💾 Save Content Plan';
        
        if (result.success) {
            alert('✅ Content plan saved!');
            location.reload();
        } else {
            alert('❌ Error: ' + result.error);
        }
    }

    async function startScheduler() {
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '⏳ Starting...';

        const res = await fetch('/start-scheduler', { method: 'POST' });
        const result = await res.json();
        
        btn.disabled = false;
        btn.textContent = '▶️ Start Auto-Posting';
        
        alert(result.message);
        if (result.success) location.reload();
    }

    async function stopScheduler() {
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '⏳ Stopping...';

        const res = await fetch('/stop-scheduler', { method: 'POST' });
        const result = await res.json();
        
        btn.disabled = false;
        btn.textContent = '⏹️ Stop Auto-Posting';
        
        alert(result.message);
        if (result.success) location.reload();
    }

    async function saveCampaignSettings() {
        const date = startDate.value;
        const n = numRuns.value;

        if (!date) return alert('❌ Please choose a start date.');

        const payload = {
            start_date: date,
            num_runs: n ? parseInt(n) : null
        };

        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '⏳ Saving...';

        const res = await fetch('/set-campaign-settings', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(payload)
        });

        const result = await res.json();
        
        btn.disabled = false;
        btn.textContent = '💾 Save Settings';
        
        if (result.success) {
            alert('✅ Campaign settings saved!');
            location.reload();
        } else {
            alert('❌ ' + result.error);
        }
    }

    async function clearCampaignSettings() {
        if (!confirm('Clear all campaign settings?')) return;

        const res = await fetch('/clear-campaign-settings', { method: 'POST' });
        const result = await res.json();

        if (result.success) {
            alert('✅ Settings cleared.');
            location.reload();
        } else {
            alert('❌ Error: ' + result.error);
        }
    }
</script>

</body>
</html>
'''

# === ROUTES ===
@app.route('/')
def index():
    content_plan = load_content_plan()
    schedule_times = load_schedule_times()
    current_day = get_current_day_key()
    day_posts = content_plan.get(current_day, [])
    
    settings = load_campaign_settings()
    start_date = settings.get('start_date')
    num_runs = settings.get('num_runs')
    days_remaining = get_days_remaining()
    
    end_date = None
    if start_date and num_runs:
        try:
            start_dt = datetime.strptime(start_date, '%Y-%m-%d')
            end_dt = start_dt + timedelta(days=num_runs - 1)
            end_date = end_dt.strftime('%Y-%m-%d')
        except:
            pass
    
    return render_template_string(
        HTML_TEMPLATE,
        running=scheduler_running,
        content_plan=json.dumps(content_plan, indent=2),
        schedule_times=schedule_times,
        current_day=current_day,
        day_posts=day_posts,
        start_date=start_date,
        num_runs=num_runs,
        days_remaining=days_remaining,
        end_date=end_date,
        post_log=post_log,
        log_count=len(post_log),
        auth_success=auth_status["success"],
        auth_message=auth_status["message"],
        enumerate=enumerate,
        min=min
    )

@app.route('/post', methods=['POST'])
def post():
    data = request.json
    result = post_tweet(data['text'], data.get('add_extras', True))
    return jsonify(result)

@app.route('/save-content', methods=['POST'])
def save_content():
    try:
        content = request.json['content']
        plan = json.loads(content)
        save_content_plan(plan)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/start-scheduler', methods=['POST'])
def start_scheduler_route():
    global scheduler_running, scheduler_thread
    
    if not auth_status["success"]:
        return jsonify({"success": False, "message": "❌ Authentication failed. Fix your API credentials first."})
    
    if scheduler_running:
        return jsonify({"success": False, "message": "⚠️ Scheduler is already running"})
    
    content_plan = load_content_plan()
    if not content_plan or "error" in content_plan:
        return jsonify({"success": False, "message": "❌ Please add content to your plan first"})
    
    scheduler_running = True
    scheduler_thread = threading.Thread(target=run_scheduler)
    scheduler_thread.daemon = True
    scheduler_thread.start()
    
    return jsonify({"success": True, "message": f"✅ Scheduler started! Posting Day {get_current_day_key()} content"})

@app.route('/stop-scheduler', methods=['POST'])
def stop_scheduler_route():
    global scheduler_running
    scheduler_running = False
    schedule.clear()
    return jsonify({"success": True, "message": "✅ Scheduler stopped!"})

@app.route('/add-time', methods=['POST'])
def add_time():
    try:
        new_time = request.json['time']
        times = load_schedule_times()
        
        if new_time in times:
            return jsonify({"success": False, "message": "This time already exists"})
        
        times.append(new_time)
        times.sort()
        save_schedule_times(times)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/remove-time', methods=['POST'])
def remove_time():
    try:
        index = request.json['index']
        times = load_schedule_times()
        
        if 0 <= index < len(times):
            times.pop(index)
            save_schedule_times(times)
            return jsonify({"success": True})
        else:
            return jsonify({"success": False, "message": "Invalid index"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/set-campaign-settings', methods=['POST'])
def set_campaign_settings():
    try:
        data = request.json
        start_date = data.get('start_date')
        num_runs = data.get('num_runs')
        
        datetime.strptime(start_date, '%Y-%m-%d')
        
        if num_runs is not None:
            num_runs = int(num_runs)
            if num_runs < 1 or num_runs > 365:
                return jsonify({"success": False, "error": "Number of runs must be between 1 and 365"})
        
        save_campaign_settings(start_date, num_runs)
        current_day = get_current_day_key()
        days_remaining = get_days_remaining()
        
        return jsonify({
            "success": True,
            "current_day": current_day,
            "days_remaining": days_remaining
        })
    except ValueError:
        return jsonify({"success": False, "error": "Invalid date format"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/clear-campaign-settings', methods=['POST'])
def clear_campaign_settings():
    try:
        if os.path.exists(START_DATE_FILE):
            os.remove(START_DATE_FILE)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

# === MAIN ===
if __name__ == "__main__":
    print("🚀 Starting X Auto-Poster Web UI...")
    print("📱 Open your browser to: http://localhost:5000")
    print(f"📅 Current cycle day: {get_current_day_key()}/14")
    
    if auth_status["success"]:
        print("✅ Authentication successful!")
    else:
        print(f"❌ Authentication failed: {auth_status['message']}")
        print("\n🔧 To fix authentication:")
        print("   1. Go to https://developer.twitter.com/en/portal/dashboard")
        print("   2. Create a new app or use existing one")
        print("   3. Generate API keys with Read & Write permissions")
        print("   4. Update your .env file with the correct credentials")
    
    print("\nPress Ctrl+C to stop\n")
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)