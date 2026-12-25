# teste da função 1
from analise_notas import extrair_notas


resultado1 = extrair_notas("Programa_1_Notas/notas_teste.csv")

assert resultado1 == ([8.0, 6.0], 3)



from analise_notas import resumir_notas

resultado = resumir_notas([])

assert resultado == {'quantidade':0,
                     'media':None,
                     'menor':None,
                     'maior':None,
                     'aprovados': 0}




