'''1. Definir o caminho do arquivo CSV.

2. Chamar extrair_notas() e guardar:
   - Lista de notas validas.
   - Quantidade de descartados.

3. Passar a lista valida para resumir_notas().

4. Guardar o dicionario retornado.

5. Exibir o dicionario e a quantidade
   de registros descartados.'''

import csv

# Etapa 1 - leitura do arquivo .csv e limpeza

def extrair_notas(caminho):
    notas_validas = []
    descartados = 0
    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for row in leitor:
            try:
               nota = float(row['nota'])
               if 0 <= nota <= 10:
                notas_validas.append(nota)
               else:
                   descartados+=1
            except (ValueError, TypeError): # ValueError : float('abc')-> não converte,
                #typeError: float(None) -> recebe um tipo inadequado
                descartados+=1
                
    return notas_validas, descartados

def resumir_notas(notas):
    
    # vamos checar primeiro se a lista está vazia
    
    d_vazio = {'quantidade' : 0,
               'media' : None,
               'menor' : None,
               'maior' : None,
               'aprovados' : 0}
    if notas == []:
        
        return d_vazio
    # Se não esta vazia, então:
    else:
        quantidade = len(notas)
        menor = min(notas)  #essas duas são nativas no python
        maior = max(notas)
        soma = sum(notas) # permite somar todos os elementos de uma lista
        aprovados = sum(nota>=6 for nota in notas) # mais lindo do que escrever um laço for
        
        '''aprovados = 0
        for i in notas:
            if i>=6:
                aprovados+=1'''

        
        media = soma/quantidade
        dicionario = {
            'quantidade' : quantidade,
            'media' : media,
            'menor' : menor,
            'maior' : maior,
            'aprovados' : aprovados}
        return dicionario

if __name__ == '__main__':
    notas, descartados = extrair_notas("Programa_1_Notas/notas_teste.csv")
    
    resultado = resumir_notas(notas)
    
    print(resultado)
    print("Registros Descartados: ", descartados)
