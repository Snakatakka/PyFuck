import parser
import executor
from parser import compile
from executor import *

def main(file_name):
    print(compile(file_name))
        
main("brainfuck.txt")