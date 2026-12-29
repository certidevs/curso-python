# Claves y ajustes fuera del código

`buzon/ajustes.py` lee los ajustes del fichero `.env` de la raíz o de las variables de entorno, y no enseña la clave al imprimirlos. Copia el ejemplo, escribe una clave inventada y ejecuta el programa:

```bash
cp 15-apis/06-configuracion-secretos/.env.example .env
uv run python 15-apis/06-configuracion-secretos/arranque.py
```

`.gitignore` deja fuera tu `.env`. Al repositorio solo se sube `.env.example`, sin valores secretos.
