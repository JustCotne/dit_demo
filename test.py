print("hello world")
print("hello world")
input("")
print("hello world")
print("hello world")
print("hello world")
print("hello world")
print("hello world")
print("hello world")






import json
import difflib


def modzebna():
    with open("data.json","r") as file:
        dictionary= json.load(file)
        word = input("sheiyvanet sadziebo sityva: ").lower()
        if word in dictionary:
            print(f'{word} - {dictionary[word]}')
        else:
            match = difflib.get_close_matches(word,dictionary,1,0.6)
            if len(match) > 0:
                while True:
                    match_input= input(f'"{match[0]}" - am sityvas xom ar edzebdi? (y/n): ').lower()
                    if match_input =="y":
                        print(f'{match[0]} - {dictionary[match[0]]}')
                        break
                    elif match_input =="n":
                        print("tqven mier sheyvanili sityva ver moidzbena!!!")
                        break
                    else:
                        print("archevani arasworia!!!")
            else:
                print("tqven mier sheyvanili sityva ver moidzbena!!!")