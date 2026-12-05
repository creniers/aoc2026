import re
from abc import ABC, abstractmethod

class Instruction(ABC):
    @abstractmethod
    def execute(self, previous_number: int) -> int:
        pass

class Number(Instruction):
    def __init__(self, number: int):
        self.number = number

    def execute(self, previous_number: int) -> int:
        cp = previous_number * 10 + self.number
        return cp if cp < 10000 else previous_number

class Multiplication(Instruction):
    def __init__(self, number: int):
        self.number = number

    def execute(self, previous_number: int) -> int:
        cp = previous_number * self.number
        return cp if cp < 10000 else previous_number

class Division(Instruction):
    def __init__(self, number: int):
        self.number = number

    def execute(self, previous_number: int) -> int:
        return previous_number // self.number

class ValueReplace(Instruction):
    def __init__(self, numberA: int, numberB: int):
        self.numberA = numberA
        self.numberB = numberB

    def execute(self, previous_number: int) -> int:
        return int(str(previous_number)
            .replace(str(self.numberA), str(self.numberB)))

class OctalReplace(Instruction):
    def execute(self, previous_number: int) -> int:
        cp = int(oct(previous_number)[2:])
        return cp if cp < 10000 else previous_number

class Backspace(Instruction):
    def execute(self, previous_number: int) -> int:
        return previous_number // 10

def convert_to_instruction(inst_str: str) -> Instruction:
    if inst_str == "bksp":
        return Backspace()
    elif inst_str == "oct":
        return OctalReplace()
    elif inst_str.isdecimal():
        return Number(int(inst_str))
    elif inst_str.startswith("*") and inst_str[1:].isdecimal():
        return Multiplication(int(inst_str[1:]))
    elif inst_str.startswith("/") and inst_str[1:].isdecimal():
        return Division(int(inst_str[1:]))
    elif len(inst_str) == 4 and inst_str[1:3] == "->" and inst_str[0].isdecimal() and inst_str[3].isdecimal():
        return ValueReplace(int(inst_str[0]), int(inst_str[3]))
    else:
        raise ValueError(f"invalid: {inst_str}")

def create_instructions_list(inst_str: str) -> list[Instruction]:
    pattern = re.compile(r'\[([^\]]+)\]')
    instruction_strs: list[str] = pattern.findall(inst_str)
    instructions: list[Instruction] = [convert_to_instruction(inst_str) for inst_str in instruction_strs]
    return instructions
