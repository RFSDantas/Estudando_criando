#Ordem de precedência 1º () 2º ** 3º * / // % 4º + -
n1 = 5 + 3 * 2
print(n1)
n2 = 3 * 5 + 4.10 ** 2
print(n2)
n3 = 3 * (5 + 4) ** 2
print(n3,end=' ')
print(f'A soma é \n  {n1 * n2 * n3:.3f}.') # \n quebra a linha. end=' ' mantem o print de baixo nessa linha, entre as aspas pode colocar uma mensagem ou espaços.
numero_inteiro = int(input('Digite um número aqui: '))
print(f'O antecessor de {numero_inteiro} é {numero_inteiro - 1} e o sucessor dele é {numero_inteiro + 1}')
#Achando a raiz quadrada
valor = int(input('Digite um valor '))
print(f'O do dobro de {valor} é {valor * 2} e o triplo é {valor * 3} \nA raiz quadrada é {valor ** (0.5):.2f}.')
#calculando a média da nota do aluno
nota1 = float(input('Digite aqui qual foi a nota da primeira unidade '))
nota2 = float(input('Digite aqui qual foi a nota da segunda unidade '))
nota3 = float(input('Digite aqui qual foi a nota da terceira unidade '))
nota4 = float(input('Digite aqui qual foi a nota da quarta unidade '))
media = (nota1 + nota2 + nota3 + nota4) / 4
print(f'A sua média é {media}')
#achando quantos centimetros tem em metros
metro = float(input('Digite aqui quantos metros você precisa '))
converte = metro * 100
milimetros = metro * 1000
print(f'A quantidade de metro deseja possui {converte:.0f}cm em Milimetros é igual a {milimetros:.0f}mm')
#tabuada de um valor
#tabua = int(input('Digete o valor que você quer mostrar a tabuada '))
#resul = tabua * 1

#convertendo em dolar
real = float(input('Digite aqui quanto você tem e REAIS e vamo te mostrar quantos dolares você poder adquirir. Digite '))
dolarizando = real / 5.26
print(f'Você pode adiquiri {dolarizando:.2f} com essa quantidade de reais.')
#calculando quantidade de tinta para pintar uma parede
larg = float(input('Insira a largura da sua parede '))
altu = float(input('Insira a altura da sua parede '))
area = larg * altu
tinta = area / 2
print(f'Sua parede possuí {area:.2f} de altura, vamos precisar de {tinta:.2f}L de tinta para pintar sua parede.')
#adicionando 5% de desconto no valor do produto
produto = float(input('Digite o valor do produto '))
desconto = produto * 5 / 100
print(f'O valor com desconto é {produto - desconto}.')
#aumentando 15% do valor do funcionário
salario = float(input('Digite aqui o seu salário atual '))
aumento = (salario + (salario * 15 /100))
print(f'Seu salário a partir do próximo passa a ser de {aumento:.2f}')
#calculando a o valor do alguel levando em consideração km e dias
km = float(input('Quantos KM você percorreu? '))
dias_de_aluguel = float(input('Quantos dias você ficou com o carro? '))
print(f'Você fez {km:.0f}km a R$0.15 ficando R${km * 0.15}. Você ficou {dias_de_aluguel:.0f} dias com carro a R$60 a diária atingindo R${dias_de_aluguel * 60} no total.\nValor final do aluguel é de R${(dias_de_aluguel * 60) + (km * 0.15)}')