import re
from pathlib import Path

def get_memory(path:Path):
    file = open(path)
    text:str = ""
    for line in file.readlines():
        text += line
    return text

def regex_mul(memory):
    pattern = re.compile(r"mul\(([0-9]{1,3}),([0-9]{1,3})\)")
    total = 0
    for x, y in pattern.findall(memory):
        total += int(x) * int(y)
    return total

print(regex_mul(get_memory('corrupted.txt')))