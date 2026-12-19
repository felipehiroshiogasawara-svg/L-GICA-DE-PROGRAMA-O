#Exibindo a lista 
heróis=['Homem de Ferro','Capitão América','Thor','Hulk']
print(heróis)

#Acessando elementos da lista
print(heróis[0])
print(heróis[1])
print(heróis[2])
print(heróis[3])

#Verificaçõa de elementos na lista
if 'Homem de Ferro' in heróis:
    print('O Homem de Ferro está na lista')
else:
    print('O Homem de Ferro não está na lista')

# Acessando o último elemento da lista
print(heróis[-1])

#Descobrindo o tamanho de uma lista
print(len(heróis))