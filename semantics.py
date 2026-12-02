'''Semantic Similarity: starter code

Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''

import math


def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as
    described in the handout for Project 3.
    '''

    sum_of_squares = 0.0
    for x in vec:
        sum_of_squares += vec[x] * vec[x]

    return math.sqrt(sum_of_squares)

def cosine_similarity(vec1, vec2):

    sum_squared1 = 0
    sum_squared2 = 0

    for i in vec1.values():
        sum_squared1 += i ** 2

    for i in vec2.values():
        sum_squared2 += i ** 2

    # edge case for division by zero if either vector has a norm of zero

    if sum_squared1 == 0 or sum_squared2 == 0:
        return 0

    dot_product = 0

    for key in vec1:
        if key in vec2:
            dot_product += vec1[key] * vec2[key]

    return dot_product / (math.sqrt(sum_squared1) * math.sqrt(sum_squared2))

def build_semantic_descriptors(sentences):

    semantic_descriptors = {}

    for sentence in sentences:
        words_in_sentence = {}

        for word in sentence:
            words_in_sentence[word] = True # creating a dictionary of words in the sentence

        for word in words_in_sentence:
            if word not in semantic_descriptors:
                semantic_descriptors[word] = {}

            for other_word in words_in_sentence:
                if other_word != word:
                    if other_word not in semantic_descriptors[word]:
                        semantic_descriptors[word][other_word] = 1
                    else:
                        semantic_descriptors[word][other_word] += 1

    return semantic_descriptors

def build_semantic_descriptors_from_files(filenames):

    all_words_semantic_descriptors = {}

    for i in range(len(filenames)):
        f = open(filenames[i], "r", encoding="latin1")
        end_punctuation = [".", "!","?"]
        middle_punctuation = [",", "-", "--", ":", ";" ]

        for line in f:
            for letter in line:
                if letter in end_punctuation:
                    line = line.replace(letter, ".")
                elif letter in middle_punctuation:
                    line = line.replace(letter, " ")

        sentences = f.read().split(".") # returns a list (from .split) of sentences
        semantic_descriptors = build_semantic_descriptors(sentences)

        for word in semantic_descriptors:
            if word not in all_words_semantic_descriptors:
                all_words_semantic_descriptors[word] = semantic_descriptors[word]
            else:
                for other_word in semantic_descriptors[word]:
                    if other_word not in all_words_semantic_descriptors[word]:
                        all_words_semantic_descriptors[word][other_word] = semantic_descriptors[word][other_word]
                    else:
                        all_words_semantic_descriptors[word][other_word] += semantic_descriptors[word][other_word]
        f.close()


    return all_words_semantic_descriptors
    

def most_similar_word(word, choices, semantic_descriptors, similarity_fn):

    max_similarity = 0

    for i in choices:
        if word in semantic_descriptors and i in semantic_descriptors:
            similarity = similarity_fn(semantic_descriptors[word], semantic_descriptors[i])
            if similarity > max_similarity:
                max_similarity = similarity
                best_choice = i

    return best_choice

def run_similarity_test(filename, semantic_descriptors, similarity_fn):

    nb_questions = 0
    nb_correct = 0

    f = open(filename, "r", encoding="latin1")

    for line in f:
        words = line.split()
        word = words[0]
        correct_answer = words[1]
        choices = words[2:]

        best_choice = most_similar_word(word, choices, semantic_descriptors, similarity_fn)

        if best_choice == correct_answer:
            nb_correct += 1

        nb_questions += 1

    f.close()
    if nb_questions > 0:
        correct_percentage = (nb_correct / nb_questions) * 100
    elif nb_questions == 0:
        correct_percentage = 0
    
    return correct_percentage

if __name__ == "__main__":
    sem_descriptors = build_semantic_descriptors_from_files(["wp.txt", "sw.txt"])
    res = run_similarity_test("test.txt", sem_descriptors, cosine_similarity)
    print(round(res, 1), "percent of the guesses were correct")