import os
import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração da página para layout amplo 
st.set_page_config(
    page_title="Escuta Social Big Data - Bluesky",
    page_icon="🦋",
    layout="wide"
)

# 1. Função para carregar os resultados processados pelas consultas do Hive
@st.cache_data
def carregar_resultados_hive():
    pasta = "resultados_hive"
    dados = {
        "q1": pd.read_csv(os.path.join(pasta, "q1_volume_por_eixo.csv"), sep=";"),
        "q2": pd.read_csv(os.path.join(pasta, "q2_polaridade_por_eixo.csv"), sep=";"),
        "q3": pd.read_csv(os.path.join(pasta, "q3_top10_engajamento.csv"), sep=";"),
        "q4": pd.read_csv(os.path.join(pasta, "q4_evolucao_temporal.csv"), sep=";"),
        "q5": pd.read_csv(os.path.join(pasta, "q5_autores_ativos.csv"), sep=";")
    }
    return dados

try:
    resultados = carregar_resultados_hive()
except FileNotFoundError:
    st.error("Pasta 'resultados_hive' não encontrada. Execute primeiro o script 'processador_hive_local.py'.")
    st.stop()

df_q1 = resultados["q1"]
df_q2 = resultados["q2"]
df_q3 = resultados["q3"]
df_q4 = resultados["q4"]
df_q5 = resultados["q5"]

# 2. Cabeçalho 
st.title("🦋 Monitoramento de Escuta Social & Tendências (Bluesky)")
st.caption("Projeto Integrador V-B (Big Data) • Arquitetura: Python + Hadoop (HDFS) + Apache Hive + Streamlit")
st.caption("Organização Parceira: Bernadete Coelho Serviços Educacionais & PUC Goiás")
st.markdown("---")

# 3. KPIs Principais 
total_posts = df_q1["total_posts"].sum()
engajamento_total = df_q1["engajamento_acumulado"].sum()
eixo_lider = df_q1.iloc[0]["eixo"] if len(df_q1) > 0 else "N/A"

total_criticos = df_q2[df_q2["polaridade"] == "Crítico"]["quantidade"].sum()
pct_critico = (total_criticos / total_posts * 100) if total_posts > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Postagens Analisadas (HDFS)", f"{total_posts}")
col2.metric("Engajamento Total Calculado", f"{engajamento_total:,}".replace(",", "."))
col3.metric("Tema Dominante nas Redes", eixo_lider)
col4.metric("Índice de Tom Crítico", f"{pct_critico:.1f}%")

st.markdown("---")

# 4. Linha 1 de Gráficos: Resultados das Consultas 1 e 2 (HiveQL)
col_g1, col_g2 = st.columns(2)

with col_g1:
    st.subheader("📊 Consulta Hive 1: Volume e Engajamento por Eixo")
    st.caption("Mostra quais assuntos geram mais publicações e tração nas redes sociais.")
    fig_q1 = px.bar(
        df_q1,
        x="eixo",
        y="total_posts",
        color="engajamento_acumulado",
        text_auto=True,
        labels={"eixo": "Eixo Temático", "total_posts": "Qtd. de Posts", "engajamento_acumulado": "Engajamento"},
        color_continuous_scale="Blues"
    )
    st.plotly_chart(fig_q1, use_container_width=True)

with col_g2:
    st.subheader("🎯 Consulta Hive 2: Polaridade por Eixo Temático")
    st.caption("Compara o tom crítico, neutro e positivo dentro de cada tema debatido.")
    fig_q2 = px.bar(
        df_q2,
        x="eixo",
        y="quantidade",
        color="polaridade",
        barmode="group",
        color_discrete_map={"Crítico": "#E53E3E", "Neutro": "#A0AEC0", "Positivo": "#38A169"},
        labels={"eixo": "Eixo Temático", "quantidade": "Quantidade", "polaridade": "Sentimento"}
    )
    st.plotly_chart(fig_q2, use_container_width=True)

st.markdown("---")

# 5. Linha 2 de Gráficos: Resultados das Consultas 4 e 5 (HiveQL)
col_g3, col_g4 = st.columns(2)

with col_g3:
    st.subheader("📈 Consulta Hive 4: Evolução Temporal dos Debates")
    st.caption("Identifica picos diários de postagens para rastrear eventos disparadores.")
    df_q4_ordenado = df_q4.sort_values(by="data_post")
    fig_q4 = px.line(
        df_q4_ordenado,
        x="data_post",
        y="volume_posts",
        markers=True,
        labels={"data_post": "Data da Publicação", "volume_posts": "Volume de Posts"}
    )
    st.plotly_chart(fig_q4, use_container_width=True)

with col_g4:
    st.subheader("🗣️ Consulta Hive 5: Perfis Mais Ativos no Monitoramento")
    st.caption("Mapeia os autores com maior impacto acumulado nas discussões coletadas.")
    if len(df_q5) > 0:
        fig_q5 = px.bar(
            df_q5.head(10),
            x="impacto_total",
            y="autor",
            orientation="h",
            text_auto=True,
            labels={"impacto_total": "Impacto (Engajamento)", "autor": "Perfil (Handle)"},
            color_discrete_sequence=["#B02BAC"]
        )
        fig_q5.update_layout(yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_q5, use_container_width=True)
    else:
        st.info("Nenhum perfil repetido encontrado nesta amostra com mais de 1 postagem.")

st.markdown("---")

# 6. Radar de Pautas: Resultado da Consulta 3 (Top 10 Viralidade)
st.subheader("🔥 Consulta Hive 3: Radar de Pautas (Top 10 Maior Engajamento)")
st.write("Publicações reais que geraram maior repercussão imediata, servindo como gatilho de apuração jornalística:")
st.dataframe(df_q3, use_container_width=True)
