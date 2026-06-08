# hello world
print("hello world")

# variaveis
nome = "Rafael"
idade = 18
altura = 1.75
lindo = True

# jogar codecombat

# funções
def verificaLindo(nomeRapaz, lindo):
    if lindo == True:
        print(f"{nomeRapaz}, vc é lindo rapaz, nunca pense o contrario")
    else:
        print(f"{nomeRapaz}, que isso rapaz, vc é lindo sim, não deixe ninguem falar o contrario")

def somarValores(n1, n2):
    return n1 + n2

# chama função
verificaLindo("sales", True)

soma = somarValores(5, 5)

# listas
listaNomes = ["Matheus", "Japones", "Sales"]
listaTudo = ["Nome", 18, 1.75, True]
listaVazia = []

# adiciona item na lista
listaVazia.append("add1")
listaVazia.append("add2")
listaVazia.append("add3")

# remove item da lista
listaVazia.remove("add1")

# HASHMAP
userMap = dict() # declara

# nomeHash[chave] = valor
userMap["Rafael"] = 18
userMap["Sales"] = 20
userMap["Maju"] = 19

age = userMap["Maju"] # pegar o valor pela chave

# deleta a key-value
del userMap["Sales"]

userMap.clear() # limpa toda a lista
