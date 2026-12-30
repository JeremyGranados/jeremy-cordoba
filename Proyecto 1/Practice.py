
"Lista de precio"

carros = {
    "bmw": 250000,
    "toyota": 180000,
    "Hyundai": 170000,
}

def mayor_precio ():
    mas_caro = max (carros, key=carros.get)
    return mas_caro

def precio_mayor ():
    mayor = max (carros.values())
    return mayor 

print("El carro mas carro es", mayor_precio(), "con un total de", precio_mayor())

def menor_precio ()