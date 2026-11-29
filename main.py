import parser
import executor
import globals
from parser import compile, parse_character

def main(file_name):
    minimized_file = compile(file_name)
    i = 0
    while (i < len(minimized_file)):
        if minimized_file[i] == "[":
            if globals.memory[globals.cur_pointer] == 0:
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
                i = j
        elif minimized_file[i] == "]": # Same as above, but inverted
            if globals.memory[globals.cur_pointer] != 0:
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
            parse_character(minimized_file[i])
        i += 1
        
        
main("brainfuck.txt")