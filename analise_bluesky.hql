CREATE DATABASE IF NOT EXISTS escuta_social_bd;
USE escuta_social_bd;

DROP TABLE IF EXISTS posts_bluesky;

CREATE EXTERNAL TABLE posts_bluesky (
    post_id STRING,
    data_post STRING,
    termo_busca STRING,
    autor STRING,
    eixo STRING,
    polaridade STRING,
    likes INT,
    reposts INT,
    respostas INT,
    engajamento INT,
    texto STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ';'
STORED AS TEXTFILE
LOCATION '/user/hadoop/bluesky_dados/'
TBLPROPERTIES ("skip.header.line.count"="1");

-- CONSULTA 1: Volume e engajamento por Eixo Temático
SELECT eixo, COUNT(post_id) AS total_posts, SUM(engajamento) AS engajamento_acumulado, ROUND(AVG(engajamento), 2) AS media_engajamento
FROM posts_bluesky GROUP BY eixo ORDER BY total_posts DESC;

-- CONSULTA 2: Distribuição de Polaridade (Sentimento) por Eixo
SELECT eixo, polaridade, COUNT(post_id) AS quantidade, ROUND(AVG(likes), 1) AS media_likes
FROM posts_bluesky GROUP BY eixo, polaridade ORDER BY eixo, quantidade DESC;

-- CONSULTA 3: Top 10 Postagens de Maior Engajamento
SELECT data_post, autor, eixo, polaridade, engajamento, texto
FROM posts_bluesky ORDER BY engajamento DESC LIMIT 10;

-- CONSULTA 4: Evolução Temporal das Discussões
SELECT data_post, COUNT(post_id) AS volume_posts, SUM(respostas) AS total_debates_respostas
FROM posts_bluesky GROUP BY data_post ORDER BY data_post DESC;

-- CONSULTA 5: Ranking de Autores Mais Ativos
SELECT autor, COUNT(post_id) AS qtd_publicacoes, SUM(engajamento) AS impacto_total
FROM posts_bluesky GROUP BY autor HAVING COUNT(post_id) > 1 ORDER BY impacto_total DESC LIMIT 15;

#(codigo para avaliação das queries Hive, by Maria eduarda e Gemini.)