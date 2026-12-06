import re 


# Here is where I am reading the content from the news article

with open("news_article.txt", "r", encoding= "utf-8") as file:
    article = file.read()

print(article)


# This is where the function that counts how many times a specific word appears is

def count_specific_word(text, search_word):
    words = text.split()
    count = 0

    for word in words:
        if word.lower().strip(".,!?;:\"'()") == search_word.lower():
            count += 1

    return count


search_word = input("Enter a word to search for: ")
result = count_specific_word(article, search_word)
print(search_word, "appears", result, "times in this article.")


#This is the function that identifies the most common word

def identify_most_common_word(text):
    words = text.lower().split()
    word_count = {}

    for word in words:
        word = word.strip(".,!?;:\"'()“”‘’")

        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = max(word_count, key=word_count.get)

    return (most_common) 


most_common = identify_most_common_word(article)
print("The most common word is:", most_common)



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


average_length = calculate_average_word_length(article) 
print("Average word length:", round(average_length, 2))


# This is the function that counts the number of paragraphs

def count_paragraphs(text):
    paragraphs = text.split("\n\n")

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count


paragraph_count = count_paragraphs(article)
print("Number of paragraphs: ", paragraph_count) 


#This is the funcrion thT counts the number of sentences

def count_sentences(text):
    sentences = 0

    for character in text:
        if character in ".!?":
            sentences += 1

    return sentences 


sentence_count = count_sentences(article)
print("Number of sentences: ", sentence_count)