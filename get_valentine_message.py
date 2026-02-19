#!/usr/bin/env python3
import json
import random
import datetime
import os

def get_valentine_message():
    """Generate a special Valentine's message"""
    
    # Romantic messages database
    romantic_messages = [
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
    
    # Get current date and time
    now = datetime.datetime.now()
    date_str = now.strftime("%B %d, %Y")
    
    # Select random message
    message = random.choice(romantic_messages)
    
    # Create Python-specific response
    response = {
        "message": f"🐍 Python says: {message}<br>📅 {date_str}",
        "timestamp": now.isoformat(),
        "python_version": "3.x"
    }
    
    return response

def save_choice_to_file(choice_data):
    """Save user's choice to a file"""
    filename = "valentine_choices.txt"
    timestamp = datetime.datetime.now().isoformat()
    
    with open(filename, 'a') as f:
        f.write(f"[{timestamp}] User chose: {choice_data.get('choice', 'unknown')}\n")

# Main execution
if __name__ == "__main__":
    # Get the input data (from PHP/JS)
    try:
        # Read from stdin (if called from command line)
        input_data = sys.stdin.read() if not os.environ.get('REQUEST_METHOD') else None
        
        if input_data:
            data = json.loads(input_data)
            if data.get('choice') == 'yes':
                save_choice_to_file(data)
        
        # Always return a Valentine message
        result = get_valentine_message()
        
        # Output as JSON
        print("Content-Type: application/json\n")
        print(json.dumps(result))
        
    except Exception as e:
        # Fallback response
        error_response = {
            "message": "🐍 Python wishes you a Happy Valentine's Day! 💖"
        }
        print("Content-Type: application/json\n")
        print(json.dumps(error_response))