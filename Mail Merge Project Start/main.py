with open("./Input/Names/invited_names.txt", "r") as f:
    names = f.readlines()

# Clean names
cleaned_names = []
for name in names:
    name = name.replace("\n", "")
    cleaned_names.append(name)

# Collect generic text as list of strings
generic_text = open("./Input/Letters/starting_letter.txt", "r")
generic_text_lines = generic_text.readlines()

# For each name, look through each string in list and change [name] to name
# Then append the updated text lines to new files
for name in cleaned_names:
    for line in generic_text_lines:
        personalized_text = line.replace("[name]", f"{name}")
        with open(f"./Output/ReadyToSend/letter_to_{name}.txt", "a") as letter:
            for line in personalized_text:
                letter.write(line)








    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp