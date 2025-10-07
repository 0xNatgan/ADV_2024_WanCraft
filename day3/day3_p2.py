import re
from pathlib import Path

def get_memory(path:Path):
    file = open(path)
    text:str = ""
    for line in file.readlines():
        text += line
    return text

def regex_mul_instruction(memory):
    # Find do(), don't(), or valid mul(X,Y) in order
    pattern = re.compile(r"do\(\)|don't\(\)|mul\(([0-9]{1,3}),([0-9]{1,3})\)")
    
    total = 0
    enabled = True
    
    for match in pattern.finditer(memory):
        if match.group(0) == "do()":
            enabled = True
        elif match.group(0) == "don't()":
            enabled = False
        else:
            if enabled:
                x = int(match.group(1))
                y = int(match.group(2))
                total += x * y
    return total

print(regex_mul_instruction(get_memory('corrupted.txt')))