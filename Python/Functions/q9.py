def count_words(sentence):
    word_count = {}

    for word in sentence.lower().split():
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count


result = count_words("The cat and the dog and the bird")
print(result)