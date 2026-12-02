
from parser.parser import Parser

p = Parser("teste_parser.asm")

while p.hasMoreInstructions():
    p.advance()

    print("Instrução:", p.current)
    print("Tipo:", p.instructionType())

    if p.instructionType() == "A_INSTRUCTION":
        print("Símbolo:", p.symbol())

    elif p.instructionType() == "C_INSTRUCTION":
        print("Dest:", p.dest())
        print("Comp:", p.comp())
        print("Jump:", p.jump())

    elif p.instructionType() == "L_INSTRUCTION":
        print("Símbolo:", p.symbol())

    print("-------------------")
