import random

# قائمة الكلمات
words = ["maab", "noura", "sara"]
word = random.choice(words)
wrong=[]
# تجهيز الفراغات بنفس عدد حروف الكلمة
space = ["_"] * len(word)
print(" ".join(space))

# عدد المحاولات
lives = 6

# أشكال الرجل المشنوق (من الأكثر خطورة للأقل)
hungman = [
    """
     +-----+
     |     |
     O     |
    /|\\    |
    / \\    |
           |
    =========
    """,
    """
     +-----+
     |     |
     O     |
    /|\\    |
    /      |
           |
    =========
    """,
    """
     +-----+
     |     |
     O     |
    /|\\    |
           |
           |
    =========
    """,
    """
     +-----+
     |     |
     O     |
    /|     |
           |
           |
    =========
    """,
    """
     +-----+
     |     |
     O     |
     |     |
           |
           |
    =========
    """,
    """
     +-----+
     |     |
     O     |
           |
           |
           |
    =========
    """
]

# الحلقة الرئيسية
while "_" in space and lives > 0:
    user = input("Please guess a letter: ").lower()
    
    if user not in word :
        
        if user not in wrong:
            wrong.append(user)
            lives -= 1
            print("Wrong guess!")
            print(hungman[lives]) 
      
            
    else:
        for position in range(len(word)):
            if user == word[position]:
                space[position] = user

    print(" ".join(space))

# بعد انتهاء الحلقة
if lives == 0:
    print("Sorry, you lose!")
    print("""
     +-----+
     |     |
     O     |
    /|\\    |
    / \\    |
           |
    =========
    """)
    print(f"The word was: {word}")
else:
    print("Good job, you won!")
