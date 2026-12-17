-- Consultas SQL de apoio ao suporte técnico
-- Cenário: sistema interno com usuários, equipamentos e chamados.
-- Compatível com PostgreSQL; ajuste nomes de tabelas/colunas ao seu banco.

-- 1) Usuários sem acesso há mais de 90 dias (revisão de contas inativas)
SELECT id, nome, email, ultimo_acesso
FROM usuarios
WHERE ultimo_acesso < CURRENT_DATE - INTERVAL '90 days'
   OR ultimo_acesso IS NULL
ORDER BY ultimo_acesso NULLS FIRST;

-- 2) Chamados abertos por categoria e prioridade (fila do suporte)
SELECT categoria, prioridade, COUNT(*) AS total
FROM chamados
WHERE status IN ('aberto', 'em_atendimento')
GROUP BY categoria, prioridade
ORDER BY total DESC;

-- 3) Tempo médio de resolução por técnico no mês atual
SELECT tecnico, COUNT(*) AS resolvidos,
       ROUND(AVG(EXTRACT(EPOCH FROM (resolvido_em - aberto_em)) / 3600), 1) AS horas_medias
FROM chamados
WHERE resolvido_em >= DATE_TRUNC('month', CURRENT_DATE)
GROUP BY tecnico
ORDER BY horas_medias;

-- 4) Equipamentos por setor, com responsável (inventário)
SELECT e.setor, e.tipo, e.modelo, e.numero_serie, u.nome AS responsavel
FROM equipamentos e
LEFT JOIN usuarios u ON u.id = e.responsavel_id
ORDER BY e.setor, e.tipo;

-- 5) Chamados reabertos mais de uma vez (sinal de causa raiz não tratada)
SELECT id, titulo, categoria, reaberturas
FROM chamados
WHERE reaberturas > 1
ORDER BY reaberturas DESC;
