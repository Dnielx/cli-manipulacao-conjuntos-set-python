conjunto_a = set()

for numero in range(4):
    print(f"\n(=== Conjunto set {numero + 1}º ===)")
    numero = int(input("Digite um número: "))
    conjunto_a.add(numero)
    print(f"Adicionado número:", numero)

conjunto_b = set()

for numero in range(4):
    print(f"\n(=== Conjunto set {numero + 1}º ===)")
    numero = int(input("Digite um número: "))
    conjunto_b.add(numero)
    print(f"Adicionado número:", numero) 

conjunto_c = set()

for numero in range(4):
    print(f"\n(=== Conjunto set {numero + 1}º ===)")
    numero = int(input("Digite um número: "))
    conjunto_c.add(numero)
    print(f"Adicionado número:", numero)       


def juntar(base, *outros):
    return base.union(*outros)

def interc(base, *outros):
    return base.intersection(*outros)

def updat(base):
    numeros = int(input("Número a ser adicionado: "))
    base.add(numeros)
    return base

mapa = {"conjunto_a": conjunto_a,
        "conjunto_b": conjunto_b,
        "conjunto_c": conjunto_c}

print("\nUnião dos 3 conjuntos")
uniao = juntar(conjunto_a, conjunto_b, conjunto_c)
print(uniao)

while True:
    print("\nQuais conjuntos quer fazer intersecção?")
    print("conjunto_a, conjunto_b ou conjunto_c:")
    print("conjunto_a e conjunto_b digite: AB")
    print("conjunto_a e conjunto_c digite: AC")
    print("conjunto_b e conjunto_c digite: BC")
    print("Nenhum digite: NOT")
    inter = input().upper()
    if inter == "AB":
        interseccion = interc(mapa["conjunto_a"], mapa["conjunto_b"])
        print(f"Intersecção do conjunto_a com conjunto_b")
        print(interseccion)
       
    elif inter == "AC":   
        interseccion = interc(mapa["conjunto_a"], mapa["conjunto_c"])
        print(f"Intersecção do conjunto_a com conjunto_c")
        print(interseccion)

    elif inter == "BC":
        interseccion = interc(mapa["conjunto_b"], mapa["conjunto_c"])
        print(f"Intersecção do conjunto_b com conjunto_c")
        print(interseccion)
    elif inter == "NOT":
        print("Nenhuma intersecção realizada")
        break
    else:
        print("Opção inválida")

while True:
    print("\nEm qual conjunto quer adicionar um número")
    print("Escolha o conjunto ")
    print("conjunto_a digite: conj_a")
    print("conjunto_b digite: conj_b")
    print("conjunto_c digite: conj_c")
    print("Nenhum conjunto digite: not")
    pergunta = input().strip().lower()
    if pergunta == "conj_a":
        update = updat(conjunto_a)
        print(update)
    
    elif pergunta == "conj_b":
        update = updat(conjunto_b)
        print(update)
    elif pergunta == "conj_c":
        update = updat(conjunto_c)
        print(update)

    elif pergunta == "not":
        print("Nenhum conjunto escolhido")
        break    
    else:
        print("Opção inválida") 
    
uniao_total = juntar(conjunto_a, conjunto_b, conjunto_c)
print(uniao_total)