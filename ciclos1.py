#Arreglo / Objeto / Sustantivo

frutas = ["manzana", "Peras", "Naranjas", "Kiwi", "Frutilla", "Mangos"]
JuanitoPerez = ["Rut", "Nombre", "Dirección", "Celular"]
# Recorrer arreglo 
print(frutas[2])
for i in range(6):
    print(frutas[i])

# Se utiliza principalmente para recorrer arreglos
for fruta in frutas:
    print(f"Me gusta comer: {fruta}")

# Se utiliza principalmente para mantener persistencia / Menús
a = 5
while(a>0):
    print(f"El valor de a es: {a}")
    a = int(input("Ingrese un valor: "))