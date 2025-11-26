# SESSION 5
 bandit: busca patrones inseguros codigo
 pytest: framework de pruebas

## USUARIO  GIT
git config user.name
git config user.email

## INSTALAR
python -m venv .venv
python --version
pip install bandit pytest

## VER TUS INSTALACIONES DENTRO DE (.venv)
pip list
python -m pip freeze > requirements.txt

## EJECUTAR EN CONSOLA ECENARIOS
1. bandit app_insegura.py -> revisa tu codigo y te brinda color azul advertencia , color rojo vulnerable . tiene que estar en low: 2 , high: 2 hay daño en el codigo.

2. Se creo el archivo test_Seguridad.py -> dentro de ahi se crea el archivo a detectar o vigilar

3. vulnerabilidad> test -v  (ejecutas y revisa en consola lo que muestra)






