# valentine_api.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import datetime
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Valentine's messages database
MESSAGES = [
    "You've made my heart skip a beat! 💓",
    "This is the beginning of our beautiful story 📖",
    "Together is the best place to be! 🏡",
    "You're the one I've been dreaming of 💭",
    "Love is the answer, and you are the proof 💕",
    "Every love story is beautiful, but ours is my favorite 📚",
    "You had me at 'Will you be my Valentine?' 🎯",
    "I must be a snowflake because I've fallen for you ❄️",
    "Are you made of copper and tellurium? Because you're Cu-Te 💑",
    "If you were a vegetable, you'd be a cute-cumber! 🥒"
]

# Visitor tracking file
VISITOR_FILE = 'visitor_count.txt'
CHOICES_FILE = 'valentine_choices.txt'

@app.route('/api/message', methods=['POST'])
def get_message():
    """Return a Valentine's message"""
    data = request.json
    
    # Log the choice
    with open(CHOICES_FILE, 'a') as f:
        timestamp = datetime.datetime.now().isoformat()
        choice = data.get('choice', 'unknown')
        f.write(f"[{timestamp}] User chose: {choice}\n")
    
    # Generate response
    response = {
        "message": f"🐍 Python says: {random.choice(MESSAGES)}<br>📅 {datetime.datetime.now().strftime('%B %d, %Y')}",
        "timestamp": datetime.datetime.now().isoformat(),
        "status": "success"
    }
    
    return jsonify(response)

@app.route('/api/visitor-count', methods=['GET'])
def get_visitor_count():
    """Get current visitor count"""
    try:
        with open(VISITOR_FILE, 'r') as f:
            count = int(f.read().strip())
    except:
        count = 0
    
    return jsonify({"count": count})

@app.route('/api/heartbeat', methods=['GET'])
def heartbeat():
    """Check if Python backend is running"""
    return jsonify({
        "status": "alive",
        "message": "Python backend is ready to spread love! 💝",
        "timestamp": datetime.datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Initialize visitor file if not exists
    if not os.path.exists(VISITOR_FILE):
        with open(VISITOR_FILE, 'w') as f:
            f.write('0')
    
    app.run(debug=True, port=5000)