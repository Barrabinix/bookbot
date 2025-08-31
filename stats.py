
def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()

def get_num_words(test):
    num_words = len(test.split())
    return num_words

def get_num_characters(text):
    char_count = {}
    for char in text.lower():
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_on(char_dict):
    char_list = []
    for char, count in char_dict.items():
        if char.isalpha():
            char_list.append({'char': char, 'count': count}) 
    def get_count(item):
        return item['count']
    char_list.sort(key=get_count, reverse=True)
    for item in char_list:
        print(f"{item['char']}: {item['count']}")
