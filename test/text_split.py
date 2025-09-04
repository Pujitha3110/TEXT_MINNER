from utils.positive_words import positive_words
from utils.negative_words import negative_words
from utils.neutral_words import neutral_words

sample_sentences = [
    'The movie wasn’t bad, but it wasn’t exactly good either.',

'I’m happy it’s over, but I’m also a little sad it ended.',

'The service was slow, but the food was amazing.',

'He failed, yet somehow it was the best experience of his life.',

'The new phone looks great, but it breaks too easily.',

'I had a wonderful time waiting three hours in line. (sarcasm)',

'Her performance was average, though some moments were brilliant.',

'The weather was pleasant, but the traffic was horrible.',

'I didn’t hate the book, but I wouldn’t say I loved it either.',

'The teacher was strict, yet surprisingly kind at times.',

'It’s fine, I guess. (neutral words, but meaning can shift)',

'He spoke with confidence, but his ideas were terrible.',

'The app looks modern, but it constantly crashes.',

'The food was cheap, but it tasted great.',

'I would have been happy if it weren’t so expensive.'
]

def positive_check(word):
    return word.lower() in positive_words

def negative_check(word):
    return word.lower() in negative_words

def neutral_check(word):
    return word.lower() in neutral_words

for sentence in sample_sentences:
    sentence_score=0
    words = sentence.split()
    for test_word in words:
        score = 0
        is_positive = positive_check(test_word)
        is_negative = negative_check(test_word)
        is_neutral = neutral_check(test_word)
        if is_positive:
            score += 1
        if is_negative:
            score -= 1
        sentence_score += score
    print(f"{sentence} ===> {sentence_score}")