# ages = {"Ayşe":20, "Can":19, "Zeynep":21,}
#
# # empty = {}
# # print(ages)
# # print(len(ages))
# #
# # print(ages["Ayşe"])
# # for key in ages.keys():
# #     print(key)
#
# # for key, value in ages.items():
# #     print(key, value)
#
# print(ages["Can"])
# ages["Mehmet"] = 30
#
# print(ages["Mehmet"])

def lettertable(text):
    alphabet = "abcdefghijklmnoprstuvyzxw"
    count = {}
    for ch in text.lower():
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    for letter in sorted(count):
        print(letter, count[letter])

sentence = input("Enter a sentence: ")
lettertable(sentence)