#Contando as palavras de uma lista
palavras=['amor','banana','amor','solidão','vida','saudade', 'amor']
for palavra in palavras:
    if palavras.count(palavra)>1:
        print(palavra)


#Contagem de elementos
soma=0
lista=['amor','banana','amor','solidão','vida','saudade', 'amor']
for elemento in lista:
    if lista.count(elemento)>1:
        soma+= 1
print(soma)

#Multiplicação de elementos
num=[1,2,3,4]
for nume in num:
    print(nume*1.75)