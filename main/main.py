
import sys

from parser.parser import Parser
from code.code import dest, comp, jump
from symbol_table.symbol_table import SymbolTable


def assemble(input_file, output_file):
    symbol_table = SymbolTable()

    # PRIMEIRA PASSAGEM: registrar os rotulos
    parser = Parser(input_file)
    rom_address = 0

    while parser.hasMoreInstructions():
        parser.advance()

        instruction_type = parser.instructionType()

        if instruction_type == "L_INSTRUCTION":
            symbol_table.addEntry(parser.symbol(), rom_address)
        else:
            rom_address += 1

    # SEGUNDA PASSAGEM: traduzir as instrucoes
    parser = Parser(input_file)
    variable_address = 16

    with open(output_file, "w") as output:
        while parser.hasMoreInstructions():
            parser.advance()

            instruction_type = parser.instructionType()

            if instruction_type == "A_INSTRUCTION":
                symbol = parser.symbol()

                if symbol.isdigit():
                    value = int(symbol)

                elif symbol_table.contains(symbol):
                    value = symbol_table.getAddress(symbol)

                else:
                    value = variable_address
                    symbol_table.addEntry(symbol, value)
                    variable_address += 1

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
    if len(sys.argv) != 2:
        print("Uso: python -m main.main caminho/arquivo.asm")
        return

    input_file = sys.argv[1]

    if not input_file.endswith(".asm"):
        print("Erro: o arquivo de entrada deve ter a extensao .asm")
        return

    output_file = input_file[:-4] + ".hack"

    assemble(input_file, output_file)

    print(f"Arquivo traduzido com sucesso: {output_file}")


if __name__ == "__main__":
    main()
