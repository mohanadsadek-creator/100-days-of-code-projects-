#put all names in a list
with open("/Users/user/PycharmProjects/Mail Merge Project/input/Names/invited_names.txt") as names:
    names_list = names.readlines()
#create the letter
with open("/Users/user/PycharmProjects/Mail Merge Project/input/letters/starting_letter.txt",mode="r") as letter_draft:
    letter = letter_draft.read()
    for n in names_list:
        stripped_name = n.strip()

        name = letter.replace("mohanad", n)
        with open(f"/Users/user/PycharmProjects/Mail Merge Project/Output/ReadyToSend/letter for {stripped_name}.docx", mode="w") as new_letter:
            new_letter.write(stripped_name)

