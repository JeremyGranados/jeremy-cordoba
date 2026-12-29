"""
Voy a estar practicando, quiero sacar los promedios 
"""

primer_periodo = [88]

segundo_periodo = [89]

tercer_periodo = [80]


def calcular_promedio():
    notas = primer_periodo + segundo_periodo + tercer_periodo
    promedio = sum(notas) / len(notas)
    print("El total de las tres notas, su promedio final es", f"{promedio:.2f}")


calcular_promedio()
