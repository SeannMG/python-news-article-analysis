import re 


# This is where the function that counts how many times a specific word appears is

def count_specific_word(text, search_word):
    words = re.findall(r"[A-Za-z]+", text.lower())
    search_word = search_word.lower()

    count = 0
    index = 0

    while index < len(words):
        if words[index] == search_word:
            count += 1

        index += 1

    return count



#This is the function that identifies the most common word

def identify_most_common_word(text):
    words = re.findall(r"[A-Za-z]+", text.lower())
    word_count = {}

    if len(words) == 0:
        return None

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1


    most_common = max(word_count, key=word_count.get)

    return most_common




# This is the function that calculates the average word length

def calculate_average_word_length(text):
    words = re.findall(r"[A-Za-z]+", text)

    if len(words) == 0:
        return 0 

    total_length = 0

    for word in words:
        total_length += len(word)

    average = total_length / len(words)

    return average



# This is the function that counts the number of paragraphs

def count_paragraphs(text):
    if text.strip() == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count



#This is the funcrion that counts the number of sentences

def count_sentences(text):
    if text.strip() == "":
        return 1

    sentences = 0

    for character in text:
        if character in ".!?":
            sentences += 1

    return sentences


# Here is where I am reading the content from the news article

if __name__ == "__main__":

    with open("news_article.txt", "r", encoding= "utf-8") as file:
        article = file.read()

    print (article)

    search_word = input("Enter a word to search for: ")

    result = count_specific_word(article, search_word)
    print(search_word, "appears", result, "times in this article.")


    most_common = identify_most_common_word(article)
    print("The most common word is:", most_common)

    average_length = calculate_average_word_length(article)
    print("Average word length:", round(average_length, 2))

    paragraph_count = count_paragraphs(article)
    print("Number of paragraphs:", paragraph_count)

    sentence_count = count_sentences(article)
    print("Number of sentences:", sentence_count)



