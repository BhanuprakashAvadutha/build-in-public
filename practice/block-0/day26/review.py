# Write a function long_words(words, size). 
# It returns a list of all words that have more letters than size. At the bottom, add:

# 
# You should get:

# ['python', 'agent']

def long_words(words: list[str], size: int) -> list[str]:
    data = []
    for word in words:
        if len(word) > size:
            data.append(word)
    return data 

print(long_words(["ai", "python", "agent", "code"], 4))