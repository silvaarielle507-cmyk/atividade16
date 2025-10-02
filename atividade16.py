# Converta a tupla (5, 8, 12) em uma lista, adicione o número 20 e converta de volta em tupla.
tupla_original = (5, 8, 12)
lista_convertida = list(tupla_original)
lista_convertida.append(20)
tupla_final = tuple(lista_convertida)
print(tupla_final)
