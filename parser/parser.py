
class Parser:
    def __init__(self, filename):
        with open(filename, "r") as f:
            self.lines = []

            for line in f:
                line = line.split("//")[0].replace(" ", "").strip()

                if line:
                    self.lines.append(line)

        self.index = -1
        self.current = None

    def hasMoreInstructions(self):
        return self.index + 1 < len(self.lines)

    def advance(self):
        if self.hasMoreInstructions():
            self.index += 1
            self.current = self.lines[self.index]

    def instructionType(self):
        if self.current.startswith("@"):
            return "A_INSTRUCTION"

        if self.current.startswith("("):
            return "L_INSTRUCTION"

        return "C_INSTRUCTION"

    def symbol(self):
        return self.current.strip("@()")

    def dest(self):
        return self.current.split("=")[0] if "=" in self.current else ""

    def comp(self):
        c = self.current.split("=")[-1]
        return c.split(";")[0]

    def jump(self):
        return self.current.split(";")[1] if ";" in self.current else ""
