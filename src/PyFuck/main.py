import click

valid_chars = ["+", "-", "[", "]", ",", ".", "<", ">"]
memory : list[int] = [0]
cur_pointer : int = 0

for i in range(20):
    memory.append(0)

@click.command()
@click.option('--f', help='The file you want to compile.')
def main(f):
    global memory
    global cur_pointer
    minimized_file = compile(f)
    i = 0
    while (i < len(minimized_file)):
        try:
            print(i, minimized_file[i])
            if minimized_file[i] == "[":
                if memory[cur_pointer] == 0:
                    lbs = 0 # The number of left brackets besides this one
                    j = i + 1
                    while True:
                        if minimized_file[j] == "]":
                            if lbs == 0: # Checks if the right bracket found corresponds to this left bracket
                                break # If so, we break out of the loop
                            else:
                                lbs -= 1 # If not, we decrease the amount of left brackets by one
                        elif minimized_file[j] == "[":
                            lbs += 1
                        j += 1     
                    i = j + 1
                else:
                    i += 1
                    continue
            elif minimized_file[i] == "]": # Same as above, but inverted
                if memory[cur_pointer] != 0:
                    rbs = 0
                    j = i - 1
                    while True:
                        if minimized_file[j] == "[":
                            if rbs == 0:
                                break
                            else:
                                rbs -= 1
                        elif minimized_file[j] == "]":
                            rbs += 1
                        j -= 1
                    i = j
                else:
                    i += 1
                    continue
            else:
                parse_character(minimized_file[i])
                i += 1
        except:
            return

def strip_characters(string : str, characters : list):
    for char in string:
        if char in characters:
            continue
        else:
            string = string.replace(char, '')
    return string

def compile(file):
    minimized : str = ''
    with open(file) as file:
        for line in file:
            formatted_line = strip_characters(line, valid_chars)
            minimized = minimized + formatted_line
    return minimized

def parse_character(character):
    # print(character)
    if character == "+":
        plus()
    elif character == "-":
        minus()
    elif character == "<":
        left_angle()
    elif character == ">":
        right_angle()
    elif character == ".":
        period()
    else:
        comma()

def plus():
    global cur_pointer
    global memory
    memory[cur_pointer] += 1

def minus():
    global cur_pointer
    global memory
    memory[cur_pointer] -= 1

def left_angle():
    global cur_pointer
    cur_pointer -= 1

def right_angle():
    global cur_pointer
    cur_pointer += 1

def period():
    global cur_pointer
    global memory
    print(chr(memory[cur_pointer]))

def comma():
    global cur_pointer
    global memory
    variable = int(input())
    memory[cur_pointer] = variable