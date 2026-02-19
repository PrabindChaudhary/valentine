#!/usr/bin/env python3
# python_wrapper.py - CGI wrapper for Python scripts
import cgi
import cgitb
import json
import random
import datetime

cgitb.enable()  # Enable error reporting

print("Content-Type: application/json")
print()  # Empty line required for CGI

try:
    # Get form data
    form = cgi.FieldStorage()
    
    # Generate Valentine's message
    messages = [
        "You've made my heart skip a beat! 💓",
        "This is the beginning of our beautiful story 📖",
        "Together is the best place to be! 🏡",
        "You're the one I've been dreaming of 💭",
        "Love is the answer, and you are the proof 💕"
    ]
    
    response = {
        "message": f"🐍 Python says: {random.choice(messages)}<br>📅 {datetime.datetime.now().strftime('%B %d, %Y')}",
        "timestamp": datetime.datetime.now().isoformat()
    }
    
    print(json.dumps(response))
    
except Exception as e:
    print(json.dumps({"message": "🐍 Python sends Valentine's love! 💖"}))