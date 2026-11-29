import executor
from executor import *

valid_chars = ["+", "-", "[", "]", ",", ".", "<", ">"]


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