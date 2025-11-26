# Ruta: /app_insegura.py

"""
Ejemplo d ecodigo con una practica insegura
"""

def ejecutar_comando(cmd):
    #shell=True puedes permitir ejecutar comandos maliciosos

    import subprocess
    # subprocess.call([cmd])
    subprocess.call(cmd, shell=True)


    """
    Ejmeplo con codigo correcto
    """

def ejecutar_comando_seguro(cmd):
    print("Hola soy cun codigo seguro a ejecutar")
