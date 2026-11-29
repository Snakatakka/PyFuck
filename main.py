def main():
    text = "++++----[][],.<> This would be valid brainfuck if it weren't for all these horrid letters!"
    valid_chars = ["+", "-", "[", "]", ",", ".", "<", ">"]
    print(text)
    print(strip_characters(text, valid_chars))

def strip_characters(string : str, characters : list):
    for char in string:
        if char in characters:
            continue
        else:
            string = string.replace(char, '')
    return string
        
main()
