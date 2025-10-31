import pandas as pd
import os
import sys


PASTA_DE_ENTRADA = 'novos'
PASTA_DE_SAIDA = 'novos'


def processar_csvs():
    """
    Processa arquivos CSV de uma pasta de entrada, adiciona uma coluna com o nome
    do arquivo (que também é o nome da coluna) e os salva em uma pasta de saída, 
    verificando a contagem de linhas.
    """
    if not os.path.isdir(PASTA_DE_ENTRADA):
        print(f"ERRO: Diretório de entrada '{PASTA_DE_ENTRADA}' não encontrado.")
        sys.exit(1) 

    os.makedirs(PASTA_DE_SAIDA, exist_ok=True)
       
    try:
        lista_de_arquivos = [f for f in os.listdir(PASTA_DE_ENTRADA) if f.endswith('.csv')]
    except FileNotFoundError:
        print(f"ERRO: A pasta '{PASTA_DE_ENTRADA}' não foi encontrada.")
        return

    if not lista_de_arquivos:
        print(f"AVISO: A pasta '{PASTA_DE_ENTRADA}' está vazia ou não contém arquivos .csv.")
        return

    print(f"Iniciando processamento de {len(lista_de_arquivos)} arquivos CSV...")

    arquivos_processados = 0
    erros = 0
    ignorados = 0

    for nome_arquivo in lista_de_arquivos:
        
        caminho_entrada = os.path.join(PASTA_DE_ENTRADA, nome_arquivo)
        caminho_saida = os.path.join(PASTA_DE_SAIDA, nome_arquivo)
        
        try:
            
            df = pd.read_csv(caminho_entrada, header=1)
            
            
            linhas_originais = df.shape[0]


            df.insert(loc=0, column=nome_arquivo, value=nome_arquivo)
            
            df.to_csv(caminho_saida, index=False)
            
           
            try:
                df_saida = pd.read_csv(caminho_saida) 
                linhas_saida = df_saida.shape[0]

                if linhas_originais == linhas_saida:
                    print(f"  Feito e Verificado: {nome_arquivo} ({linhas_originais} linhas)")
                    arquivos_processados += 1
                else:
                    print(f"  ERRO DE VERIFICAÇÃO: {nome_arquivo}. Original: {linhas_originais}, Saída: {linhas_saida}")
                    erros += 1
            except Exception as e_verif:
                print(f"  ERRO AO TENTAR VERIFICAR {nome_arquivo}: {e_verif}")
                erros += 1

            
        except pd.errors.EmptyDataError:
            print(f"  AVISO: {nome_arquivo} está vazio ou contém apenas o cabeçalho. Ignorando.")
            ignorados += 1
        except pd.errors.ParserError:
            print(f"  ERRO: O '{nome_arquivo}' não parece ser um arquivo CSV válido.")
            erros += 1
        except Exception as e:
            print(f"  FALHA AO PROCESSAR {nome_arquivo}: {e}")
            erros += 1

    print("\n--- Processamento Concluído ---")
    print(f"Arquivos processados e verificados: {arquivos_processados}")
    print(f"Arquivos ignorados (vazios, etc.): {ignorados}")
    print(f"Arquivos com erro (leitura/verificação): {erros}")
    print(f"Arquivos modificados salvos em: '{PASTA_DE_SAIDA}'")


if __name__ == "__main__":
    processar_csvs()