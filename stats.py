# Function that count the words in text
def count_words(text):
    total = text.split()
    return len (total)


# Function that counts every character in text and stores it in a dictionary
def count_characters(text):
    total_characters = {}
    for i in text:
        lowered = i.lower()
        if lowered not in total_characters:
            total_characters[lowered] = 1
        else:
            total_characters[lowered] += 1
    return total_characters


def sorting(char_dict):
    char_list = []
    for char, count in char_dict.items():
        char_list.append({"char": char, "num": count})

    def sort_on(item):
        return item["num"]
    
    char_list.sort(reverse=True, key=sort_on)

    return char_list
