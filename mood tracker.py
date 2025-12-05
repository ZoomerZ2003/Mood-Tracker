import random

# --- Interactive Mood Tracker App with Mood-Specific Replies ---

# Suggestions/questions for each mood
mood_suggestions = {
    "sad": [
        "Try doing a hobby you enjoy. What hobby would you like to do now?",
        "Call or message a friend or family member. Who could you reach out to?",
        "Listen to your favorite music. What song makes you feel better?",
        "Write down something that makes you happy, even if small. What is it?",
        "Go for a short walk or stretch. Where could you take a small walk?"
    ],
    "decent": [
        "Take a deep breath and relax for a few minutes. How does it feel?",
        "Drink water and refresh yourself. Did it help?",
        "Do a small task or activity you like. What will you do now?",
        "Write one positive thought about your day. What is it?",
        "Try to smile and notice something around you. What did you notice?"
    ],
    "happy": [
        "Write down why you feel happy today. What is the reason?",
        "Share your happiness with someone. Who will you share it with?",
        "Do something productive with your energy. What will you do?",
        "Reflect on your good mood and what caused it. What made you happy?",
        "Take a moment to be grateful for this happiness. What are you grateful for?"
    ]
}

# Mood-specific responses after user responds
mood_responses = {
    "sad": [
        "That sounds like a good step towards feeling better! 🌟",
        "Keep going—you’re doing something positive for yourself! 😊",
        "I’m glad you shared that. Remember, small steps matter!",
        "Nice! Engaging in things you like can really lift your mood.",
        "Great effort! Keep focusing on what makes you happy."
    ],
    "decent": [
        "Good job taking a moment for yourself! 🌼",
        "Nice! Small positive actions add up over time.",
        "Thanks for sharing! Keep noticing the little things.",
        "Well done! A little reflection can make a big difference.",
        "Great! Keep doing things that make your day better."
    ],
    "happy": [
        "Wonderful! Keep enjoying your happiness! 😄",
        "Nice! Sharing your joy makes it even better!",
        "Awesome! Reflecting on happiness helps you appreciate it more.",
        "Great! Stay mindful of the good things in your day.",
        "Fantastic! Keep spreading your positive energy!"
    ]
}

print("Welcome to the Interactive Mood Tracker App! 🌈")
print("You can enter your mood multiple times a day and get suggestions/questions to reflect.\n")

while True:
    user_mood = input("How are you feeling right now? (sad / decent / happy) or type 'quit' to exit: ").lower()
    
    if user_mood == "quit":
        print("Goodbye! Take care of yourself! 🌟")
        break

    if user_mood in mood_suggestions:
        # Pick 2 random suggestions/questions
        suggestions = random.sample(mood_suggestions[user_mood], 2)
        
        for suggestion in suggestions:
            print("\n" + suggestion)
            user_response = input("Your response: ")
            # Give a random mood-specific reply
            print(random.choice(mood_responses[user_mood]))
            
    else:
        print("Sorry, I don't recognize that mood. Please type: sad, decent, or happy.")
    
    print("\n---\n")

