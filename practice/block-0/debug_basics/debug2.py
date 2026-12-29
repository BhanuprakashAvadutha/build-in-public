words = ["hi", "agent", "code"]
letters = 0

for word in words:
    print("before:", word, letters)
    letters = len(word) + letters
    

print("letters:", letters)