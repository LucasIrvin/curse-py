"""
Formatação básica de strings
s - string
d - int
f - float
.<número de dígitos>f
x ou X - Hexadecimal
(Caractere)(><^)(quantidade)
> - Esquerda
< - Direita
^ - Centro
= - Força o número a aparecer antes dos zeros
Sinal - + ou -
Ex.: 0>-100,.1f
Conversion flags - !r !s !a 
"""

variavel = 'ABC'

print(f'{variavel}')
print(f'{variavel: >10}') #Esquerda
print(f'{variavel: <10}.') #Direita
print(f'{variavel:$^10}.') #Centro
print(f'{1000.4837483487348:0=+10,.1f}') #Casa descimais com virgula e sinal positivo
print(f'O hexadecimal de 1500 é {1500:08X}') #O 8 é a quantidade de casa decimais
print(f'{variavel!r}') 