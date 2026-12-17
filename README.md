# TI Suporte — Automação e Diagnóstico

![CI](https://github.com/GabriielSantana/ti-suporte-automacao/actions/workflows/ci.yml/badge.svg)

Coleção de scripts e documentação de **suporte técnico e infraestrutura**, criada para automatizar as tarefas mais repetitivas do dia a dia de um analista de suporte: inventário de máquinas, diagnóstico de rede, consultas SQL de apoio e registro de incidentes resolvidos.

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `python/` | Scripts de inventário e diagnóstico de rede (multiplataforma) |
| `powershell/` | Scripts equivalentes para ambiente Windows |
| `sql/` | Consultas SQL comentadas para apoio ao suporte |
| `troubleshooting/` | Incidentes documentados: sintoma, causa, solução e prevenção |

## Scripts Python

Pré-requisito: Python 3.10+ (sem dependências externas).

```bash
# Inventário da máquina (SO, CPU, memória, disco, rede) em JSON/CSV
python python/inventario.py --formato json
python python/inventario.py --formato csv --saida inventario.csv

# Diagnóstico de rede: DNS, ping e portas de um host
python python/diagnostico_rede.py exemplo.com --portas 80,443
```

## Scripts PowerShell (Windows)

```powershell
# Inventário rápido da estação
.\powershell\inventario.ps1

# Teste de conectividade com relatório
.\powershell\teste-conectividade.ps1 -HostAlvo "exemplo.com"
```

## SQL

Consultas comentadas em `sql/consultas-suporte.sql`: usuários sem acesso recente, chamados por categoria/status, equipamentos por setor e outras perguntas comuns do suporte.

## Troubleshooting

Cada arquivo em `troubleshooting/` segue o mesmo roteiro: **sintoma → hipóteses → testes → causa raiz → solução → prevenção**. É o registro que transforma atendimento repetido em conhecimento reutilizável.

## Autor

**Gabriel Santana** — Analista de TI / Suporte e Sistemas, formado em Análise e Desenvolvimento de Sistemas (2024).

- GitHub: https://github.com/GabriielSantana
- LinkedIn: https://www.linkedin.com/in/gabriel-gomes-25a8451b9
