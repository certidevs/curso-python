import os
import json


def total_con_iva(precios):
    acumulado = 0
    for precio in precios:
        acumulado += precio
    resultado = acumulado * 1.21
    return acumulado
