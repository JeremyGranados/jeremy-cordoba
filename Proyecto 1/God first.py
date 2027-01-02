
from corazon import dibujar_corazon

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

def numero ():
    numero_7 = input("Colocar un 7: " ).strip()
    if numero_7 == ("7"):
        dibujar_corazon ()
    else:
        print("Colocar solo el numero 7:" )

presencia()
versiculo()
versiculo_2()
numero ()
    
