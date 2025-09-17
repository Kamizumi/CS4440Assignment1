# -------------------------------------------------------------------------
# AUTHOR: Timothy Tsang
# FILENAME: Assignment1-CS4440
# SPECIFICATION: Calculate similarity
# FOR: CS 4440 (Data Mining) - Assignment #1
# TIME SPENT: how long it took you to complete the assignment
# -----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy or pandas.
#You have to work here only with standard dictionaries, lists, and arrays

# Importing some Python libraries
import csv
from sklearn.metrics.pairwise import cosine_similarity
import math
documents = []

#reading the documents in a csv file
with open('cleaned_documents.csv', 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         documents.append(row)


row_number = []
text_content = []
for row in documents:
    row_number.append(row[0])
    if len(row) > 1:
        text_content.append(row[1].strip().lower())
    else:
        text_content.append("")

#Building the document-term matrix by using binary encoding.
#You must identify each distinct word in the collection using the white space as your character delimiter.
#--> add your Python code here
terms = set()
for text in text_content:
    for word in text.split():
        terms.add(word)

indexed_Word = {}
index = 0
for word in terms:
    indexed_Word[word]= index
    index += 1


docTermMatrix = []
docMagnitude = []

for text in text_content:
    vector = [0] * len(indexed_Word)
    words = text.split()
    for word in words:
        if word in indexed_Word:
            vector[indexed_Word[word]] = 1
    docTermMatrix.append(vector)
    docMagnitude.append(sum(vector))

# Compare the pairwise cosine similarities and store the highest one
# Use cosine_similarity([X], [Y]) to calculate the similarities between 2 vectors
# --> Add your Python code here
def cosine_similarity(x,y):
    dotProduct = 0
    for i in range(len(x)):
        if x[i] ==  1 and y[i] == 1:
            dotProduct += 1
    magnitude_x = math.sqrt(sum(x))
    magnitude_y = math.sqrt(sum(y))

    if magnitude_x == 0 or magnitude_y == 0:
        return 0

    return dotProduct / (magnitude_x * magnitude_y)



# Print the highest cosine similarity following the information below
# The most similar documents are document 10 and document 100 with cosine similarity = x
# --> Add your Python code here
max_similarity = 0
best_pair = []

for i in range(len(docTermMatrix)):
    for j in range(i + 1, len(docTermMatrix)):
        similarity = cosine_similarity(docTermMatrix[i], docTermMatrix[j])
        if similarity > max_similarity:
            max_similarity = similarity

            best_pair = [i,j]

print(best_pair)
print(f"The documents with the most similarity are documents {row_number[best_pair[0]]} and {row_number[best_pair[1]]}. They have a cosine similarity of {max_similarity : .3f}")

