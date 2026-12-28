"""
Python = Linguagem de programação
Tipo de tipagem = Dinâmica / Forte
str -> string -> texto
Strings são textos que estão entre aspas simples ou duplas
"""

print(1234) 

# Aspas simples
print('Lucas Irvin')
print(1, 'Lucas "Irvin"')

# Aspas duplas
print("Lucas Irvin")
print(2, "Lucas 'Irvin'")

# Escape - Se eu quiser colocar aspas simples dentro de uma string que está entre aspas simples, eu preciso usar o caractere de escape (\)
print('Lucas \'Irvin\'') # Lucas 'Irvin'

# r - se eu quiser que o caractere de escape seja ignorado, eu posso usar o r antes da string
print(r'Lucas \'Irvin\'') # Lucas \'Irvin\'