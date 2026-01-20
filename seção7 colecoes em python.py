"""
Listas

Listas em Python funciona como vetores/matrizes (arrays) em outras linguagens, com a diferença de serem DINÂMICOS 
e também de podermos colocal QUALQUER tipo de dado.

Linguagem C/Java: arrays.
    - Possuem tipos e tamanho de dados fixos:
    Ou seja, nestas lingugagens se você criar um array do tipo int e com tamanho igual a 5, este
    arraysempre será do tipo inteiro e poderá ter no máximo 5 valores.

Já em python:

    -Dinâmico: Não possuem tamanho fixo: Ou seja, podemos criar a lista e simplismente ir adicionando elementos:
    -Qualquer tipo de dado: Não possuem tipo de dado fixo: Ou seja, podemos colocar qualquer tipo de dado:

As listas em python são representadas por colcheter : []

#Podems checar se determiado valor está contido na lista

num = 4
if num in lista1:
    print(f'contem o numero {num}')
else:
    print(f'nao contem o numero {num}')

if 'f' in lista5:
    print('Contem a letra f')
else:
    print('não Contem a letra f')

#Podemos facilmente ordenar uma lista

lista1.sort()
print(lista1)
lista5.sort()
print(lista5)

#Podemos facilmente contar o numero de ocorrencias de um valor em uma lista

print(lista1.count(1))
print(lista5.count('R'))

#Podemos facilmente adicionar elementos em listas
#OBS: Para adicionar elementos em listas, utilizamos a função append
#OBS: Com append, nós só conseguimos adicionar 1 elemento por vez

print(lista1)
lista1.append(45)
print(lista1)
lista1.sort()
print(lista1)
lista1.append([100, 101, 102])
print(lista1)
lista6 = [1,2,3,4,5]
lista1.append(lista6)
print(lista1)

#OBS: extend adiciona o/os elementos na lista como elemento unico e não como uma lista completa como o append

lista1.extend(lista6) 
print(lista1)
lista1.extend(lista5) 
print(lista1)

#Podemos inserir um novo elemento na lista informando a posição do indice
#OBS: Isso não substitui o valor inicial. O menso será deslocado para a direita da lista, ou seja, 
#se eu adicionar um numero em determinada posição na lista, todos os valores que estão na posição a 
#direita dele, todos serão deslocados pra direita.
lista1.insert(0, 1010)
print(lista1)

#Podemos facilmente juntar duas ou mais listas

lista7 = lista1 + lista2 #faz o mesmo que a função extend
print(lista7)

lista1.extend(lista2)
print(lista1)

print(lista1)
print(lista2)

#OBS: Podemos facilmente inverter os elementos da lista basta usar a função .reverse

lista1.reverse()
lista2.reverse()

print(lista1)
print(lista2)

#Mesma coisa de usar um slice
print(lista1[::-1])
print(lista2[::-1])


#Podemos facilmente copiar uma lista usando a função .copy()

lista6 = lista1.copy()

print(lista1)
print(lista6)

#Podemos facilmente contar a quantidade de elementos existem dentro da lista usando a função len
cont = len(lista2)
print(f'exitem {cont} elementos na lista')

#Podemos facilmente eliminar o ultimo elemento da lista usando a função pop
#O pop não só elimina como me retorna o elemento removido da lista
#Se não houver elemento no indice informado, teremos um erro, indexerror
print(lista5)
removido = lista5.pop()
print(lista5) 

print('o elemento removido é',removido)

#tambem podemos remover um elemento de uma determinada posição da lista, tambem usando pop

vizu = lista5.pop(0)

print('A lista é ->',lista5)
print('O elemento removido é -> ',vizu)


#Podemos facilmente remover todos os elementos das lista usando a função clear

print(lista5)

lista5.clear()
print('Lista limpa ->',lista5)

#Podemos facilmente fazer uma multiplicação de uma lista usando o *

nova = [1,2,3]
print(nova)
nova = nova * 3
print(nova)

#Podemos facilmente converter uma string para uma lista usando o .split
#OBS: Por padrão o split separa os elementos da lista pelo espaço entre eles

#Ex 1:
nome = 'Rafael Romao da Silva'
print(nome)
nome = nome.split()
print(nome)

#Ex 2:

nome = 'Rafael, Romao, da, Silva'
print(nome)
nome = nome.split()
print(nome)
nome = 'Rafael, Romao, da, Silva'
nome = nome.split(',') # -> Podemos falar para o programa tb, que o separador da minha lista não é 
mais o espaço e sim a ( , ).
print(nome)

#Convertendo uma lista em string

lista6 = ['rafael', 'romao', 'da', 'silva']
print(lista6)

nome = ' '.join(lista6) #Com o join eu quero dizer que, nessa lista, pega cada elemento e atribui 
espaço entre eles e monta uma string pra mim.
print(nome)
nome = '-'.join(lista6) #Pega essa lista pra mim e separa ela pelo elemento que está entre aspas simples .join(lista6)
print(nome)

#Em resumo, em lista podemos colocar todo tipo de dado e manipular da forma que a gente quiser, 
#inclusive podemos misturar tipos de dados em uma mesma lista.

lista = [1, 1.2, True, 'Rafa', 'r', [1,2,3], 12345678910]
print(lista)

#Iterando sobre listas usando for.

#Exemplo 1:
soma = 0
lista = lista1.sort()
for elemento in lista1:
    print(elemento)
    soma = soma + elemento
print(soma)

#Exemplo 2:
soma =''
for elemento in lista2:
    print(elemento)
    soma = soma + elemento
print(soma)

#Iterando sobre lista usando o while:

#Exemplo 1, vamos fazer uma lista de comparas e ir adicionando o produto no carrinho:

carrinho = []
produto = ''

while produto != 'sair':
    print("Adicione um produto na lista ou digite 'sair', para sair")
    produto = input()
    if produto != 'sair':
        carrinho.append(produto)
        
for produto in carrinho:
    print(produto)


    
#Utilizando variáveis em listas

numeros = [1, 2, 3, 4, 5]
print(numeros)

num1 = 1
num2 = 2
num3 = 3
num4 = 4
num5 = 5

numeros = [num1, num2, num3, num4, num5]
print(numeros)

#Fazemos acesso aos elementos de forma indexada
#           0         1        2        3
cores = ['Verde', 'Amarelo', 'azul', 'branco']

print(cores[0])
print(cores[1])
print(cores[2])
print(cores[3])


#Fazendo acesso aos elementos de forma indexada inversa
#Para entender melhor o indice negativo, pense na lista como um angulo de 360 graus,
#onde a um sinal positivo e um negativo de cada lado do circulo.

#          -4        -3       -2       -1
cores = ['Verde', 'Amarelo', 'azul', 'branco']
print(cores[-1])
print(cores[-2])
print(cores[-3])
print(cores[-4])


for cor in cores:
    print(cor)

indice = 0

while indice < len(cores):
    print(cores[indice])
    indice = indice + 1

#           0         1        2        3
cores = ['Verde', 'Amarelo', 'azul', 'branco']

# Gerar inidice em um for

for indice, cor in enumerate(cores):
    print(indice,cor)

#Listas aceitam valores repetidos

lista = []
lista.append(42)
lista.append(19)
lista.append(42)
print(lista)

# Vamos conhecer outros métodos não tão importantes mas tambem úteis

#EX 1:
#Encontrar o indice de um elemento na lista

numeros = [5, 5, 6, 7, 8, 5, 8, 9, 10]
produtos = ['ps2', 'ps3', 'ps4']

#Em qual indice da lista está o valor 6?
print(numeros.index(6))

#Em qual indice da lista está o valor 9?

print(numeros.index(9))

#OBS: Caso tenha o mesmo valor em mais de uma posição na lista, o index retorna o que está primeiro da direta pra esquerda.
print(numeros.index(8))
print(numeros.index(8))

# OBS: caso não tenha esse elemento na lista, será apresentado um erro
#print(numeros.index(15)) -> ERRO

#Podemos fazer busca dentro de um range, ou seja, qual indice começar a buscar
print(numeros.index(5, 1)) #Buscando a partir do indice 1
print(numeros.index(5, 2)) #Buscando a partir do indice 2
#OBS: Caso não tenha este elemento na lista, será apresentado ERRO
#Podemos fazer busca dentro de um range, inicio/fim

print(numeros.index(8, 3, 5)) #Buscar o valor 8 entre os indices 6 e 8 da minha lista


# Revisão de slicing

# range(inicio:fim:passo)
# Lista[inicio:fim:passo]

#Trabalhando com slice de lista com o parâmetro 'inicio'

lista = [1, 2, 3, 4]

print(lista[1:]) #Iniciando no indice com 1 e pegando todos os restantes 
#OBS: LEMBRANDO QUE TAMBEM PODEMOS PEGAR OS NUMEROS NEGATIVOS, LEMBRAR DO CIRCULO 360
print(lista[::]) # : : -> DOIS PONTOS SIGNIFICA QUE VOÇE QUER PEGAR TODOS OS INDICES DA LISTA

lista = [1, 2, 3, 4]

# Trabalhando com slice de lista com o parâmetro 'fim'

print(lista[:2]) # Começa em 0, pega até o indice 2 Menos (-1), que no caso gera o resultado da lista [1, 2]

print(lista[:4]) # Começa em 0, pega até o indice 4 - 1


#Trabalhando com slice de lista com o parâmetro 'passo'

print(lista[::2]) #Começa em 0, vai até o final, de 2 em 2
#lista[1::2] comça em 1 neste caso

#OBS: TAMBEM PODEMOS USAR COM NUMEROS NEGATIVOS

print(lista[1::-1]) #Começa da posição 1 e vem da direita pra esquerda regredindo


# Invertendo valores em uma lista

nomes = ['Geek', 'University']

nomes[0], nomes[1] = nomes[1], nomes[0]
print(nomes)

nomes = ['Geek', 'University']

nomes.reverse()
print(nomes)

# Soma, Valor_Máximo, Valor_Mínimo, Tamanho
# * Se os valores forem todos inteiros ou reais. Menos o len, o len é para qualquer tipo de dado não só para int e float

lista = [1, 2, 3, 4, 5, 6]

print(sum(lista)) # soma
print(max(lista)) # máximo valor
print(min(lista)) # mínimo valor
print(len(lista)) # tamanho da lista


# Transformar uma lista em tupla

lista = [1, 2, 3, 4, 5, 6]
print(lista)
print(type(lista))

tupla = tuple(lista)
print(tupla)
print(type(tupla))

# Desempacotamento de lista

lista = [1, 2, 3]

num1, num2, num3 = lista

print(num1)
print(num2)
print(num3)

#OBS: Se tivermos um número diferente de elementos na lista ou variáveis para receber os dados, teremos ValueError

# Copiando uma lista para outra (Shallow Copy e Deep Copy)

# Forma 1 - Deep Copy

lista = [1, 2, 3]
print(lista)

nova = lista.copy()

print(nova)

nova.append(4)

print(lista)
print(nova)

#Veja que ao ultilizamos lista.copy(), copiamos os dados da lista para uma outra lista, mas elas ficaram totalmente 
#independentes, ou seja, modificando uma lista não altera a outra, isso em python se chaam de , Deep Copy(Cópia Profunda)


"""


# Forma 2 - Shallow Copy

lista = [1, 2, 3]
print(lista)

nova = lista
print(nova)

nova.append(4)
print(lista)
print(nova)

#Veja que utilizamos a cópia via atribuição e copiamos os dados da lista para nova lista, mas após realizar
#modificação em uma das listas, essa modoficação se refletiu em ambas as listas, isso em python é chamado de Shalow Copy