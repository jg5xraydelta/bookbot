def get_num_words(text):
    words = text.split()
    return len(words)


def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def sort_on(items):
    return items["num"]

def sort_chars_list(char_dict):
	chars_dict_list = []
	for key,value in char_dict.items():
		char_dict_new = {}
		key = str(key)
		char_dict_new["char"]=key
		char_dict_new["num"]=value
		chars_dict_list.append(char_dict_new)

	chars_dict_list.sort(reverse=True, key=sort_on)
	return chars_dict_list
