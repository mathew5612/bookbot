def words_counter(book):
    return len(book.split())

def character_counter(text):
    text = text.lower()
    character_dic = {}
    for character in text:
        if character in character_dic:
            character_dic[character] += 1
        else:
            character_dic[character] = 1
    return character_dic

def sort_on(items):
    return items["num"]

def sort_dict(dictionary):
    pairs_list = []
    for key in dictionary:
        pairs_list.append({"name":key, "num": int(dictionary[key])})
    pairs_list.sort(reverse=True, key=sort_on)
    return pairs_list

