Var_promedio = list()
def Promedio(LISTA):
    resultado = sum(LISTA) / len(LISTA)
    return resultado
C_Promedio = True
while C_Promedio:
    numero_nuevo = int(input("colocar nuevo numero: "))
    Var_promedio.append(numero_nuevo)
    T_Promedio = input("Desea Terminar Promedio 'Y' si desea Continuar 'N' Y/N")
    if T_Promedio == "Y":

        C_Promedio = False
    else:
        C_Promedio = True
Resultado = Promedio(Var_promedio)

Numero_Anterior = Resultado + 15
print(f"Resultado: {Resultado}") #sdflISADHPSIdvhposidv

Numero_Anterior = Resultado + 1
print(f"Resultado: {Resultado}") #hkgaskhdgkahsdjhfdjs
