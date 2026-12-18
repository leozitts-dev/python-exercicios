# Exercício 077 - Contando vogais em Tuplas
# Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

lista = ('aprender', 'programar', 'linguagem', 'python', 'curso', 'gratis', 'estudar', 'praticar', 'trabalhar', 'mercado', 'futuro', 'desenvolvedor')

print('-' * 40)
print(f'{"ANALISADOR DE VOGAIS":^40}')
print('-' * 40)

for palavras in lista:
	print(f'\nNa palavra {palavras.upper()} temos:', end=' ')
	for letras in palavras:
		if letras.lower() in 'aeiou':
			print(letras, end=' ')
print(' ')
