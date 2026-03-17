#funciones 
#funcion sin parametros ni devulucion de valor
def saludar():
    print("hola,bienbenidos al curso de Python")

# funcion con parametros
def saludo(nombre):
    print("hola" +nombre+ "bienvenidos clases")
#funcion que devuelve valores
def suma (a,b):
    return a +b    
#llamada a la funcion 
saludo("vania yana")
saludo("paola yana")

#estbalcer valores para losparametros 
def bienvenida(nombre="estudiante"):
    print ("bienvenido",nombre)
#funcion con argumentos de variables
def sumador(*args):
    return sum(args)
#llamada a la funcion 
print(sumador(1,2,3,4,5))
print(sumador(4,5,6))
    
#llamada a la funcion
bienvenida()
bienvenida("paola")

#llamada funcion 
resultado = suma (20,10)
print("la suma es:",resultado)