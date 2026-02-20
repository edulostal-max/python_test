import csv

lista = [] #crea lista

with open("data.csv", newline="") as file: # abre csv con nombre file y lo cierra al terminar la función
    reader = csv.DictReader(file) # variable que sirve para iterar el csv 
    lista = list(reader) #guarda en una lista ende dicionarios lo del csv

adults = []

for row in lista:
    age = int(row["age"]) #guarda en la variable age el valor dentro de la clave age en cada diccionario
    if age >= 30:
        adults.append(row) #añade el diccionario a la lista adults

total_age = 0
total_salary = 0

for person in adults:
    total_age = total_age + int(person["age"]) # va sumando cada valor de age de la lista adults
    total_salary += int(person["salary"])

avg_age = total_age / len(adults)
avg_salary = total_salary / len(adults)

print(f"adults: {len(adults)}") #numero de personas
print(f"average age: {avg_age}") #media de edad
print(f"average salary: {avg_salary:.2f}") # :.1f despues de la variable es para 1 deciaml, .2f seria dos decimales...

#
#lista = [
#   {"id": "1", "name": "Ana", "age": "30", "salary": "32000"},
#  {"id": "2", "name": "Luis", "age": "25", "salary": "28000"},
#    {"id": "3", "name": "Maria", "age": "35", "salary": "38000"}
#]
#lista → lista

C#ada elemento de la lista → un diccionario

#Cada diccionario → muchos pares clave–valor

