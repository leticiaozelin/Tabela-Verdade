import itertools

n = int(input("Quantas variáveis (2 ou 3)? "))

vars_ = ['p', 'q', 'r'][:n]

print(f"Use as variáveis {vars_} e operadores: and, or, not")
formula = input("Digite a fórmula: ")

combinacoes = list(itertools.product([False, True], repeat=n))

resultados = []

print("\nTabela Verdade:")
print(" | ".join(vars_) + " | Resultado")

for comb in combinacoes:
    contexto = dict(zip(vars_, comb))
    try:
        resultado = eval(formula, {}, contexto)
    except:
        resultado = "Erro"
    
    resultados.append(resultado)
    
    valores = " | ".join(['V' if v else 'F' for v in comb])
    res_str = 'V' if resultado is True else 'F'
    print(f"{valores} | {res_str}")


total_linhas = len(combinacoes)
print(f"\nTotal de linhas: {total_linhas}")


if all(resultados):
    print("Propriedade: Tautologia")
elif not any(resultados):
    print("Propriedade: Contradição")
else:
    print("Propriedade: Contingência")