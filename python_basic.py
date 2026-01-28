import csv

lista = [] #crea lista

with open("data.csv", newline="") as file: # abre csv con nombre file y lo cierra al terminar la función
    reader = csv.DictReader(file) # guarda en formato diccionario lo del csv (clave-valor) 
    lista = list(reader)

adults = []

for row in lista:
    age = int(row["age"])
    if age <= 30:
        adults.append(row)

total_age = 0
total_salary = 0

for person in adults:
    total_age = total_age + int(person["age"])
    total_salary += int(person["salary"])

    avg_age = total_age / len(adults)
    avg_salary = total_salary / len(adults)

print(f"adults: {len(adults)}") #numero de personas
print(f"average age: {avg_age}") #media de edad
print(f"average salary: {avg_salary:.2f}") # :.1f despues de la variable es para 1 deciaml, .2f seria dos decimales...