#metodos delistas
numeros =[1,2,3,4,5]
# adicionar elementos de una lista
numeros.append(6)
print(numeros)
# insertar elementos en una posicion determinada

numeros.insert(0,-1)
print(numeros)

numeros.insert(1,0)
print(numeros)

#eliminar un elemento en su primera aparicion
numeros.remove(3)
print(numeros) 

#verificar si un elemento se encuentra en la lista
print (4 in numeros)

#tamaño de la lista 
print(len(numeros))  
#elimina elcontenido de la lista
numeros.clear()
   