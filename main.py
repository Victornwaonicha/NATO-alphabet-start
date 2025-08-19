import pandas

data_frame = pandas.read_csv("nato-phonetic-alphabet.csv")
# nato_dict = {}

#Using dictionary comprehension
phonetic_dict = {row.letter:row.code for (index, row) in data_frame.iterrows()}

while True:
    user_word = input("Please type any word: ").upper()
    try:
        output_list = [phonetic_dict[letter] for letter in user_word]
    except KeyError:
         print("Sorry, only letters please.")
    else:
        print(output_list)
        break






#Usinng the traditional method
# for (index, row) in data_frame.iterrows():
#     Key = row.letter
#     Value = row.code
#     nato_dict[row.letter] = row.code


# user_word = input("Please type any word: ").upper()
# phonetic_alph = [nato_dict[letter] for letter in user_word]




# phonetic_alph = []
# for letter in user_word:
#     phonetic_alph.append(nato_dict[letter])

# print(phonetic_alph)