import pandas as pd
import random

# ==========================================
# E - EXTRAÇÃO (Extract)
# ==========================================
def extract_data(file_path):
    """Lê os dados do arquivo CSV."""
    print(f"[*] Extraindo dados de '{file_path}'...")
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print(f"[!] Erro: Arquivo '{file_path}' não encontrado.")
        return None

# ==========================================
# T - TRANSFORMAÇÃO (Transform)
# ==========================================
def generate_ai_message(nome):
    """
    Simula uma chamada a uma API de Inteligência Artificial (como OpenAI ou Gemini).
    Para o desafio, focar no fluxo é o principal. Se quiser usar uma IA real, 
    substitua o conteúdo desta função por uma chamada de API.
    """
    dicas = [
        f"{nome}, que tal investir uma parte do seu saldo em Renda Fixa hoje para garantir o futuro?",
        f"Olá {nome}! Já pensou em criar uma reserva de emergência? O melhor momento para começar é agora.",
        f"{nome}, diversificar seus investimentos é o segredo. Conheça nossos fundos imobiliários!",
        f"Ei {nome}, os juros compostos são seus melhores amigos. Comece a investir agora e veja seu dinheiro crescer."
    ]
    return random.choice(dicas)

def transform_data(df):
    """Aplica a regra de negócio: gera uma mensagem personalizada para cada cliente."""
    print("[*] Transformando dados (Gerando mensagens personalizadas)...")
    df['Mensagem_Marketing'] = df['Nome'].apply(generate_ai_message)
    return df

# ==========================================
# L - CARREGAMENTO (Load)
# ==========================================
def load_data(df, output_path):
    """Salva os dados transformados em um novo arquivo CSV."""
    print(f"[*] Carregando dados transformados em '{output_path}'...")
    df.to_csv(output_path, index=False, encoding='utf-8')
    print("[*] Processo de carregamento concluído!")

# ==========================================
# EXECUÇÃO DO PIPELINE
# ==========================================
if __name__ == "__main__":
    input_file = "users.csv"
    output_file = "users_enriched.csv"
    
    # 1. Extração
    df_users = extract_data(input_file)
    
    if df_users is not None:
        # 2. Transformação
        df_enriched = transform_data(df_users)
        
        # Exibindo o resultado no terminal para validação
        print("\n--- Prévia dos Dados Transformados ---")
        print(df_enriched[['Nome', 'Mensagem_Marketing']])
        print("--------------------------------------\n")
        
        # 3. Carregamento
        load_data(df_enriched, output_file)
        print("\n[+] Pipeline ETL executado com sucesso!")
