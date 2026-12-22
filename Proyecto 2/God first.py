
def presencia():
    Dios = input("Crees en Dios: ").strip().lower()
    if Dios in ("si", "s"):
        print("PERFECTOOO, DIOS TE AMA MUCHISIMO")
    elif Dios in ("no", "n"):
        print("El esta dispuesto a abrazarte")
    else:
        print("Gracias por compartir tu respuesta")


def versiculo():
    misericordia = input("¿Te gustaria ver un versiculo?: ").strip().lower()
    if misericordia in ("si", "s"):
        print("Jeremias 31")
        print("Con amor eterno Te HE AMADO")
    else:
        print("El nunca se olvida de ti")


def versiculo_2():
    confianza = input("¿Quieres ver otro versiculo?: ").strip().lower()
    if confianza in ("si", "s"):
        print("Salmo 37:5")
        print("Encomienda al Señor tu camino; confía en él, y él actuará.")


presencia()
versiculo()
versiculo_2()
final = int(input("Coloca un 7: "))
print("Gracias por tu respuesta te deseo un feliz 2027 muy bendecido")

    
