import zipfile

# La contraseña no cifra nada al escribir
with zipfile.ZipFile("confidencial.zip", "w") as zip_file:
    zip_file.setpassword(b"mi_clave_secreta")
    zip_file.writestr("secreto.txt", "Ventas del trimestre")

# El contenido se lee sin dar ninguna contraseña
with zipfile.ZipFile("confidencial.zip") as zip_file:
    print(zip_file.read("secreto.txt"))
