from atproto import Client
import pandas as pd
import re
from datetime import datetime

# 1. Credenciais Bluesky 
BLUESKY_HANDLE = ".bsky.social"
BLUESKY_APP_PASSWORD = ""

# 2. Termos de busca inicial 
TERMOS_BUSCA = ["Goiás", "Goiânia", "jornalismo", "transporte público", "saúde pública"]

# 3. Regras de classificação por eixo temático e polaridade
REGRAS_EIXOS = {
    "Transporte": ["ônibus", "trânsito", "eixo", "tarifa", "engarrafamento", "acidente", "motorista", "passagem"],
    "Política": ["eleição", "prefeito", "governador", "deputado", "vereador", "câmara", "partido", "voto", "congresso"],
    "Saúde": ["saúde", "hospital", "upa", "médico", "vacina", "dengue", "sus", "remédio"],
    "Segurança": ["polícia", "roubo", "crime", "operação", "assalto", "segurança", "violência"],
    "Educação": ["escola", "aluno", "professor", "universidade", "ensino", "enem", "mec", "puc", "ufg"],
    "Imprensa / Mídia": ["jornal", "jornalismo", "notícia", "reportagem", "imprensa", "mídia", "fake news"]
}

TERMOS_CRITICOS = ["falta", "crise", "atraso", "absurdo", "vergonha", "problema", "denúncia", "risco", "caos", "péssimo"]
TERMOS_POSITIVOS = ["ótimo", "melhoria", "avanço", "parabéns", "conquista", "vitória", "sucesso", "excelente"]

def classificar_eixo(texto):
    texto_lower = texto.lower()
    for eixo, palavras in REGRAS_EIXOS.items():
        if any(re.search(r'\b' + p + r'\b', texto_lower) for p in palavras):
            return eixo
    return "Geral / Outros"

def classificar_polaridade(texto):
    texto_lower = texto.lower()
    crit = sum(1 for p in TERMOS_CRITICOS if p in texto_lower)
    pos = sum(1 for p in TERMOS_POSITIVOS if p in texto_lower)
    if crit > pos:
        return "Crítico"
    elif pos > crit:
        return "Positivo"
    return "Neutro"

def coletar_dados_bluesky():
    print("[Bluesky] Conectando à API...")
    client = Client()
    client.login(BLUESKY_HANDLE, BLUESKY_APP_PASSWORD)
    
    registros = []
    
    for termo in TERMOS_BUSCA:
        print(f" -> Buscando postagens públicas sobre: '{termo}'...")
        resposta = client.app.bsky.feed.search_posts(params={'q': termo, 'lang': 'pt', 'limit': 50})
        
        for post in resposta.posts:
            texto = post.record.text
            # normalização do formato CSV/Hive 
            texto_limpo = texto.replace("\n", " ").replace("\r", " ").replace(";", ",")
            
            data_criacao = post.record.created_at[:10] # Formato YYYY-MM-DD
            autor_handle = post.author.handle
            likes = post.like_count or 0
            reposts = post.repost_count or 0
            respostas = post.reply_count or 0
            engajamento_total = likes + (reposts * 2) + (respostas * 3)
            
            registros.append({
                "post_id": post.cid,
                "data": data_criacao,
                "termo_busca": termo,
                "autor": autor_handle,
                "eixo": classificar_eixo(texto_limpo),
                "polaridade": classificar_polaridade(texto_limpo),
                "likes": likes,
                "reposts": reposts,
                "respostas": respostas,
                "engajamento": engajamento_total,
                "texto": texto_limpo
            })
            
    df = pd.DataFrame(registros)
    df = df.drop_duplicates(subset=["post_id"])
    
    # Salvando com separador ';' e sem cabeçalho extra para facilitar carga direta no Apache Hive
    df.to_csv("dados_bluesky_tratados.csv", sep=";", index=False, encoding="utf-8")
    print(f"\n[Sucesso] {len(df)} postagens coletadas e salvas em 'dados_bluesky_tratados.csv'!")

if __name__ == "__main__":
    coletar_dados_bluesky()