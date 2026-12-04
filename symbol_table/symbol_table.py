
class SymbolTable:
    def __init__(self):
        self.symbols = {}

        # Registradores R0 a R15
        for i in range(16):
            self.symbols[f"R{i}"] = i

        # Símbolos predefinidos
        self.symbols.update({
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
            "SCREEN": 16384,
            "KBD": 24576
        })

    def addEntry(self, symbol, address):
        self.symbols[symbol] = address

    def contains(self, symbol):
        return symbol in self.symbols

    def getAddress(self, symbol):
        return self.symbols[symbol]
