
from code.code import dest, comp, jump

print("Teste dest:")
print("D =", dest("D"))
print("MD =", dest("MD"))
print("DM =", dest("DM"))
print("ADM =", dest("ADM"))

print("\nTeste comp:")
print("D+1 =", comp("D+1"))
print("M-1 =", comp("M-1"))
print("D|M =", comp("D|M"))

print("\nTeste jump:")
print("JGT =", jump("JGT"))
print("JMP =", jump("JMP"))
print("Vazio =", jump(""))
