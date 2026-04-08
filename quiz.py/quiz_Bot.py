import pyautogui

# 1. Set up the score tracker
score = 0

# 2. The Welcome Screen 
pyautogui.alert(text="Welcome to the Python & AI Master Quiz!", title="Quiz Master")

# --- QUESTION 1 ---
answer_1 = pyautogui.prompt(text="What does 'AI' stand for?", title="Question 1")

if answer_1 != None and answer_1.lower() == "artificial intelligence":
    pyautogui.alert(text="Correct! 🌟", title="Result")
    score += 1  
else:
    pyautogui.alert(text="Oops! The answer is Artificial Intelligence.", title="Result")