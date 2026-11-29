# this name sounds ominous as hell what the fuck :sob:
memory : list[int] = []
cur_pointer : int = 0

def plus():
    memory[cur_pointer] += 1

def minus():
    if memory[cur_pointer] > 0:
        memory[cur_pointer] -= 1

def left_angle():
    if cur_pointer > 0:
        cur_pointer -= 1

def right_angle():
    cur_pointer += 1

def period():
    if memory[cur_pointer] == None:
        memory[cur_pointer] = 0

    ascii_char = chr(memory[cur_pointer])
    print(ascii_char)

def comma():
    variable = int(input())
    memory[cur_pointer] = variable