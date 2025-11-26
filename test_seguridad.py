import subprocess
import sys

def test_seguridad_bandit():
    #Ejecutar Bandit sobre el archivo y guardad el resultado

    resultado = subprocess.run(
        [sys.executable, "-m", "bandit", "app_insegura.py"],
        capture_output=True,
        text=True
    )

    #si encuentra problemas de seguridad, bandit devuelve un codigo de salida distinto de 0
    assert "HIGH" not in resultado.stdout, "Bandit detecto una vulnarbilidad grave en el archivo app_insegura.py"

    