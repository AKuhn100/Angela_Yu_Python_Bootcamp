# student_dict = {
#     "student": ["Angela", "James", "Lily"],
#     "score": [56, 76, 98]
# }
#
# #Looping through dictionaries:
# for (key, value) in student_dict.items():
#     #Access key and value
#     pass
#
# import pandas
# student_data_frame = pandas.DataFrame(student_dict)
#
# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass
#
# # Keyword Method with iterrows()
# # {new_key:new_value for (index, row) in df.iterrows()}

import pandas
#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

# Load CSV
data = pandas.read_csv("nato_phonetic_alphabet.csv")
# print(data)

# Create dictionary in desired format using comprehension
dict = {row.letter:row.code for (index, row) in data.iterrows()}
# print(dict)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

# Use list comprehension to collect code words and print
def convert_string(input_word):
    try:
        np_spelling = [dict[letter] for letter in input_word.upper()]
        print(np_spelling)
    except KeyError:
        print("Please only provide letters in the english alphabet")
        convert_string(input_word=input("Give me a word and I will tell you the Nato Phonetic spelling of it:"))

convert_string(input_word = input("Give me a word and I will tell you the Nato Phonetic spelling of it:"))