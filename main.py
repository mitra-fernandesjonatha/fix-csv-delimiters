import os
import re
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# ==========================================
# DEFINIÇÕES E CAMINHOS
# ==========================================
CAMINHO_ORIGINAL = os.getenv("CAMINHO_ORIGINAL", "arquivo_original.csv")
CAMINHO_CORRIGIDO = os.getenv("CAMINHO_CORRIGIDO", "arquivo_corrigido.csv")

delimitador = os.getenv("DELIMITADOR", ";")
num_coluna_a_corrigir = int(os.getenv("NUM_COLUNA_A_CORRIGIR", 7))
num_colunas_esperadas = int(os.getenv("NUM_COLUNAS_ESPERADAS", 11))

num_colunas_inicio = num_coluna_a_corrigir - 1
num_colunas_fim = num_colunas_esperadas - num_coluna_a_corrigir

def corrigir_linha(linha):
    linha = linha.strip()
    if not linha:
        return ""
    
    partes = linha.split(delimitador)
    
    if len(partes) > num_colunas_esperadas:
        inicio = partes[:num_colunas_inicio]
        fim = partes[-num_colunas_fim:]
        
        meio_problematico = partes[num_colunas_inicio:-num_colunas_fim]
        texto_reunido = delimitador.join(meio_problematico)
        
        meio_corrigido = [f'"{texto_reunido}"']
        
        nova_linha = delimitador.join(inicio + meio_corrigido + fim)
        return nova_linha + "\n"
    
    return linha + "\n"

if __name__ == "__main__":
    print(f"Iniciando a correção do arquivo: {CAMINHO_ORIGINAL}")
    try:
        with open(CAMINHO_ORIGINAL, 'r', encoding='utf-8', errors='replace') as entrada:
            with open(CAMINHO_CORRIGIDO, 'w', encoding='utf-8') as saida:
                for linha in entrada:
                    saida.write(corrigir_linha(linha))
        
        print(f"Sucesso! Arquivo corrigido e salvo em: {os.path.abspath(CAMINHO_CORRIGIDO)}")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{CAMINHO_ORIGINAL}' não foi encontrado. Verifique o caminho no .env")
