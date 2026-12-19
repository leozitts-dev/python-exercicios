# Exercício 083 - Validando expressões matemáticas
# Crie um programa onde o usuário digita uma expressão qualquer que use parênteses. Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

exp = str(input('Digite a expressão: '))
pilha = []

for i in exp:
	if i == '(':
		pilha.append('(')
	elif i == ')':
		if len(pilha) > 0:
			pilha.pop()
		else:
			pilha.append(')')
			break

if len(pilha) == 0:
	print('Sua expressão está válida.')
else:
	print('Sua expressão está errada.')
