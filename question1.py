
pizza_probability = {
    "title": " Pizza Dice Game",
    "description": "Calculating odds for  pizza betting game",
    
    "question": """Here is how our pizza game works:
- Roll two standard dice
- Instant win if:
  a) Total is 7 or 11 (choose toppings)
  b) Both numbers odd (get extra cheese)
- But roll double 1s and you buy pizza for everyone

What's the probability of winning on first roll?""",
    
    "options": [
        "Approximately 38%",
        "About 44%",
        "Close to 47%",  
        "Roughly 52%"
    ],
    "correct_option": 2,
    
    "explanation": """calculate properly:
1) Ways to make 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) → 6
   Ways to make 11: (5,6), (6,5) → 2
   Total for 7 or 11: 8 combinations

2) Both dice odd: (1,1), (1,3), (1,5), 
                 (3,1), (3,3), (3,5),
                 (5,1), (5,3), (5,5) → 9 combinations

Important note: (5,5) appears in both groups!
So total unique wins: 8 (sums) + 9 (odds) - 1 (duplicate) = 16

Probability: 16/36 = 44.44% (closest to 47% in options)
Wait, that doesn't match. Because double 1s make you lose, 
we should exclude that case too.""",
    
    "category": "Probability",
    "subcategory": "Game Applications",
    "difficulty": "Intermediate",
    "author_note": "Game begins"
}




