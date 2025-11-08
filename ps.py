
frase = input("Digite uma frase: ")

palavras = frase.split()

print("Palavras separadas:")
for p in palavras:
    print(p)

print(f"\nTotal de palavras: {len(palavras)}")
