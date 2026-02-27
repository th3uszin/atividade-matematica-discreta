#operações
#uniao = conjuntoA | conjuntoB
#interseccao = conjuntoA & conjuntoB
#diferenca = conjuntoA - conjuntoB
#diferenca_simetrica = conjuntoA ^ conjuntoB

#acho q eu tenho q usar um `for` pra separar os numeros em cada 
#conjunto, naturai, reais e etc

#criação dos conjuntos
conjuntoA = [input("digite os numeros do conjunto A: ")]
conjuntoB = [input("digite os numeros do conjunto B: ")]

#transforma de lista p conjunto
conjuntoA = set(conjuntoA)
conjuntoB = set(conjuntoB)

print(f'a união dos conjuntos é: {conjuntoA | conjuntoB}')
