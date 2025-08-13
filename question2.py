
basketball_shot = {
    "title": "Last Second Basketball Shot",
    "description": "Quadratic equation applied to a basketball trajectory.",
    
    "question": """In a game, a player shot from 6 feet above the ground. 
The height is given by:

h(t) = -16t² + 24t + 6

(t in seconds after release, h in feet)

The rim is 10 feet high. Did the ball go in?""",
    
    "options": [
        "Peaked at 9.8 ft and missed",
        "Reached 10 ft on the way up at 0.2 s",
        "Hit the front rim at 1.3 s",
        "Passed through 10 ft twice"  # Correct
    ],
    
    "correct_option": 3,
    
    "explanation": """Set h(t) = 10:
-16t² + 24t + 6 = 10
→ -16t² + 24t - 4 = 0

Quadratic formula:
t = [-24 ± √(576 - 256)] / -32
→ t ≈ 0.19 s and t ≈ 1.31 s

The ball crossed 10 ft twice — once going up, once coming down.""",
    
    "category": "Algebra",
    "subcategory": "Quadratic Equations",
    "difficulty": "Intermediate"
}
