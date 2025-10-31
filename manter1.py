import pandas as pd
import numpy as np
import os
import sys


PASTA_DE_TRABALHO = 'CsvProcessados'
PALAVRA_PARA_BUSCAR = 'org.apache.coyote.http2.ConnectionSettingsLocal.set'
CASE_SENSITIVE = True


def adicionar_flag_cumulativa_palavra_unica():
    
    if not os.path.isdir(PASTA_DE_TRABALHO):
        sys.exit(1)
        

    try:
        lista_de_arquivos = [f for f in os.listdir(PASTA_DE_TRABALHO) if f.lower().endswith('.csv')]
        if not lista_de_arquivos:
            print(f"AVISO: Nenhum arquivo .csv encontrado em '{PASTA_DE_TRABALHO}'.")
            return
    except Exception as e:
        print(f"ERRO: Não foi possível ler a pasta de entrada: {e}")
        return

    arquivos_processados = 0
    arquivos_com_novos_matches = 0
    erros = 0

    
    palavra_busca = PALAVRA_PARA_BUSCAR
    if not CASE_SENSITIVE:
        palavra_busca = PALAVRA_PARA_BUSCAR.lower()

    for nome_arquivo in lista_de_arquivos:
        caminho_arquivo = os.path.join(PASTA_DE_TRABALHO, nome_arquivo)
        
        try:
            df = pd.read_csv(caminho_arquivo)
            
            if df.empty:
                print(f"  [AVISO] Ignorando arquivo vazio: {nome_arquivo}")
                continue

            nome_coluna_flag = '__FLAG__' 
            nome_ultima_coluna_lida = df.columns[-1]

            if nome_ultima_coluna_lida.startswith('Unnamed:'):
                df.rename(columns={nome_ultima_coluna_lida: nome_coluna_flag}, inplace=True)
            elif nome_ultima_coluna_lida == "":
                df.rename(columns={"": nome_coluna_flag}, inplace=True)
            else:
                df[nome_coluna_flag] = 0

            coluna_dados = df.iloc[:, 2].astype(str)
            
            if not CASE_SENSITIVE:
                coluna_dados = coluna_dados.str.lower()
        
            condicao_nova = (coluna_dados == palavra_busca)
            
            
            coluna_flag_antiga = df[nome_coluna_flag] 
            
            df[nome_coluna_flag] = np.where(
                (coluna_flag_antiga == 1) | (condicao_nova), 
                1, 
                0
            )

            df.rename(columns={nome_coluna_flag: ""}, inplace=True)
            df.to_csv(caminho_arquivo, index=False)
            
            if condicao_nova.any():
                print(f"  [ATUALIZADO] Nova palavra encontrada em: {nome_arquivo}")
                arquivos_com_novos_matches += 1
            else:
                print(f"  [OK] Nenhuma *nova* palavra encontrada em: {nome_arquivo}")
            
            arquivos_processados += 1
            
        except Exception as e:
            print(f"  [ERRO] Falha inesperada ao processar {nome_arquivo}: {e}")
            erros += 1

    print("\n--- Processamento Cumulativo Concluído ---")
    print(f"Arquivos processados com sucesso: {arquivos_processados}")
    print(f"*Nova* palavra encontrada em: {arquivos_com_novos_matches} arquivos")
    print(f"Arquivos com erro ou ignorados: {erros}")
    print(f"Arquivos em '{PASTA_DE_TRABALHO}' foram atualizados.")


if __name__ == "__main__":
    adicionar_flag_cumulativa_palavra_unica()