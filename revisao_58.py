# Leia uma frase e mostre:
# A palavra mais longa e a mais curta.
# A quantidade total de palavras digitadas.
# Dica: use split().
frase = input("Digite uma frase: ").strip()
palavras = frase.split()
if len(palavras) == 0:
    print("Nenhuma palavra foi digitada.")
else:
    palavra_mais_longa = max(palavras, key=len)
    palavra_mais_curta = min(palavras, key=len)
    quantidade = len(palavras)
    print(f"Palavra mais longa: {palavra_mais_longa}")
    print(f"Palavra mais curta: {palavra_mais_curta}")
    print(f"Quantidade de palavras: {quantidade}")
