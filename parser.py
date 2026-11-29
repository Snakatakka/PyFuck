def strip_characters(string : str, characters : list):
    for char in string:
        if char in characters:
            continue
        else:
            string = string.replace(char, '')
    return string

def parse_file(file):
    return