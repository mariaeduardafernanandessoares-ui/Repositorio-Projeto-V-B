import os
import shutil
import sqlite3
import pandas as pd

def executar_pipeline_bigdata():
    print("=== INICIANDO PIPELINE DE ARMAZENAMENTO E ANÁLISE (HDFS + HIVE) ===\n")

    # ETAPA 1: SIMULAÇÃO DO ARMAZENAMENTO NO HADOOP (HDFS)
    
    diretorio_hdfs = os.path.join("hdfs_simulado", "user", "hadoop", "bluesky_dados")
    os.makedirs(diretorio_hdfs, exist_ok=True)
    
    arquivo_origem = "dados_bluesky_tratados.csv"
    arquivo_destino_hdfs = os.path.join(diretorio_hdfs, arquivo_origem)
    
    if not os.path.exists(arquivo_origem):
        print(f"[Erro] O arquivo '{arquivo_origem}' não foi encontrado na pasta atual.")
        return

    shutil.copy2(arquivo_origem, arquivo_destino_hdfs)
    print(f"[HDFS] Dados ingeridos com sucesso em: {arquivo_destino_hdfs}")

    # ETAPA 2: CARGA NA TABELA ANALÍTICA 
    # (SIMULANDO APACHE HIVE METASTORE = criar uma tabela SQL relacional)
    
    df_bruto = pd.read_csv(arquivo_destino_hdfs, sep=";", encoding="utf-8")
    # normalização de data para o script .hql
    df_bruto = df_bruto.rename(columns={"data": "data_post"})
    
    # Cria um banco SQL em memória para processar as queries HiveQL
    conexao = sqlite3.connect(":memory:")
    df_bruto.to_sql("posts_bluesky", conexao, index=False, if_exists="replace")
    print(f"[Hive] Tabela 'posts_bluesky' carregada com {len(df_bruto)} registros\n")

    # Pasta onde os resultados das 5 consultas ficarão salvos para o Streamlit ler
    pasta_resultados = "resultados_hive"
    os.makedirs(pasta_resultados, exist_ok=True)

    # ETAPA 3: EXECUÇÃO DAS 5 CONSULTAS ANALÍTICAS OBRIGATÓRIAS (HIVEQL)

    consultas = {
        "q1_volume_por_eixo": """
            SELECT 
                eixo,
                COUNT(post_id) AS total_posts,
                SUM(engajamento) AS engajamento_acumulado,
                ROUND(AVG(engajamento), 2) AS media_engajamento
            FROM posts_bluesky
            GROUP BY eixo
            ORDER BY total_posts DESC;
        """,
        "q2_polaridade_por_eixo": """
            SELECT 
                eixo,
                polaridade,
                COUNT(post_id) AS quantidade,
                ROUND(AVG(likes), 1) AS media_likes
            FROM posts_bluesky
            GROUP BY eixo, polaridade
            ORDER BY eixo, quantidade DESC;
        """,
        "q3_top10_engajamento": """
            SELECT 
                data_post,
                autor,
                eixo,
                polaridade,
                engajamento,
                texto
            FROM posts_bluesky
            ORDER BY engajamento DESC
            LIMIT 10;
        """,
        "q4_evolucao_temporal": """
            SELECT 
                data_post,
                COUNT(post_id) AS volume_posts,
                SUM(respostas) AS total_debates_respostas
            FROM posts_bluesky
            GROUP BY data_post
            ORDER BY data_post DESC;
        """,
        "q5_autores_ativos": """
            SELECT 
                autor,
                COUNT(post_id) AS qtd_publicacoes,
                SUM(engajamento) AS impacto_total
            FROM posts_bluesky
            GROUP BY autor
            HAVING COUNT(post_id) > 1
            ORDER BY impacto_total DESC
            LIMIT 15;
        """
    }

    for nome_consulta, query_sql in consultas.items():
        print(f"[HiveQL] Executando consulta: {nome_consulta}...")
        df_resultado = pd.read_sql_query(query_sql, conexao)
        
        caminho_saida = os.path.join(pasta_resultados, f"{nome_consulta}.csv")
        df_resultado.to_csv(caminho_saida, sep=";", index=False, encoding="utf-8")
        
        # Mostra um pequeno resumo 
        print(f" -> {len(df_resultado)} linhas retornadas e salvas em '{caminho_saida}'.")

    conexao.close()
    print("\n--- PIPELINE CONCLUÍDO! OS 5 RESULTADOS ESTÃO PRONTOS PARA O DASHBOARD ---")

if __name__ == "__main__":
    executar_pipeline_bigdata()