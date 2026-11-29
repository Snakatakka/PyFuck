# this name sounds ominous as hell what the fuck :sob:
import globals

def plus():
    if globals.memory[globals.cur_pointer] == None:
        globals.memory[globals.cur_pointer] = 0
    globals.memory[globals.cur_pointer] += 1

def minus():
    if globals.memory[globals.cur_pointer] > 0:
        globals.memory[globals.cur_pointer] -= 1

def left_angle():
    globals.cur_pointer -= 1

def right_angle():
    globals.cur_pointer += 1

def period():
    print(globals.memory[globals.cur_pointer])
    print(chr(globals.memory[globals.cur_pointer]))

def comma():
    variable = int(input())
    globals.memory[globals.cur_pointer] = variable