def task3_markov_text_generation(text, n=2, max_words=50):
    words = text.split()
    chain = {}
    for i in range(len(words) - n):
        key = tuple(words[i:i + n])
        next_word = words[i + n]
        chain.setdefault(key, []).append(next_word)

    key = random.choice(list(chain.keys()))
    result = list(key)
    for _ in range(max_words):
        next_words = chain.get(key)
        if not next_words:
            break
        next_word = random.choice(next_words)
        result.append(next_word)
        key = tuple(result[-n:])
    print("Task 3 Output (Markov):")
    print(" ".join(result))
    print("\n" + "-"*50 + "\n")
