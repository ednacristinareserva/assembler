
import sys

from parser.parser import Parser
from code.code import dest, comp, jump


def assemble(input_file, output_file):
    parser = Parser(input_file)

    with open(output_file, "w") as output:
        while parser.hasMoreInstructions():
            parser.advance()

            instruction_type = parser.instructionType()

            if instruction_type == "A_INSTRUCTION":
                value = int(parser.symbol())

                if value < 0 or value > 32767:
                    raise ValueError(
                        f"Valor de instrucao A fora do intervalo: {value}"
                    )

                binary = "0" + format(value, "015b")
                output.write(binary + "\n")

            elif instruction_type == "C_INSTRUCTION":
                binary = (
                    "111"
                    + comp(parser.comp())
                    + dest(parser.dest())
                    + jump(parser.jump())
                )

                output.write(binary + "\n")


def main():
    if len(sys.argv) != 3:
        print("Uso: python -m main.main arquivo.asm arquivo.hack")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    assemble(input_file, output_file)

    print(f"Arquivo traduzido com sucesso: {output_file}")


if __name__ == "__main__":
    main()
