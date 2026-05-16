"""
I. Data file
All exercises use the file THE HOBBIT.txt, which is included in the same folder on
Teams as this set of tasks. Make sure the file is located in the same directory as your
Python script.

II. File Input/Output (I/O) Basics
1. Read the file hobbit.txt and print its entire content to the console.
2. Count how many lines are in the file hobbit.txt.
3. Count how many words are in the file. Treat words as sequences separated by
   whitespace.
4. Find how many times the word "Bilbo" appears in the text (case-sensitive).
5. Modify the previous task to count occurrences of "Bilbo" in a case-insensitive
   way.
6. Find the longest word in the file and print it. Treat word as an alphanumerical
   series of characters separated by whitespaces without commas or dots.
7. Count how many unique words appear in the file.
8. Create a dictionary where keys are words and values are their frequencies. Print
   the 10 most common words.
9. Find all sentences that contain the word "ring" (case-insensitive) and print them.
10. Calculate the average word length in the text.
11. Split the file into chapters (assume chapters start with the word "Chapter").
    Count how many chapters there are.
12. For each chapter, count how many times the word "Bilbo" appears.
13. Find the chapter with the highest number of occurrences of the word "dragon".
14. Remove common English stopwords (e.g., the, and, is, in) and print the 10 most
    frequent remaining words.
15. Create a new file hobbit_summary.txt that contains:
    • total number of words
    • total number of lines
    • the 5 most common words
"""
import collections
import re

# 1. Read file
with open('THE HOBBIT.txt', 'r') as file:
    content = file.read()

# 2. Count lines
lines = content.splitlines()
total_lines = len(lines)

# 3. Count words
words = content.split()
total_words = len(words)

# 4 & 5. Count "Bilbo" (case-sensitive and insensitive)
bilbo_case = content.count("Bilbo")
bilbo_any = content.lower().count("bilbo")

# 6. Longest word (removing punctuation)
clean_words = re.findall(r'\b\w+\b', content)
longest_word = max(clean_words, key=len)

# 7. Unique words
unique_words_count = len(set(word.lower() for word in clean_words))

# 8. Word frequencies (Top 10)
word_counts = collections.Counter(word.lower() for word in clean_words)
top_10 = word_counts.most_common(10)

# 9. Find sentences with "ring"
sentences = re.split(r'(?<=[.!?]) +', content)
ring_sentences = [s.strip() for s in sentences if "ring" in s.lower()]

# 10. Average word length
avg_length = sum(len(w) for w in clean_words) / len(clean_words)

# 11. Split by chapters
chapters = content.split("Chapter")
num_chapters = len(chapters) - 1

# 15. Create summary file
with open('hobbit_summary.txt', 'w') as f:
    f.write(f"Total words: {total_words}\n")
    f.write(f"Total lines: {total_lines}\n")
    f.write("Top 5 words:\n")
    for word, count in word_counts.most_common(5):
        f.write(f"{word}: {count}\n")

print(f"Lines: {total_lines}")
print(f"Words: {total_words}")
print(f"Bilbo (exact): {bilbo_case}")
print(f"Bilbo (any): {bilbo_any}")
print(f"Longest word: {longest_word}")
print(f"Unique words: {unique_words_count}")
print(f"Average word length: {avg_length:.2f}")
print(f"Chapters found: {num_chapters}")
