# Incidente: usuário sem acesso ao sistema interno

## Sintoma
Um usuário específico recebe "acesso negado" ao abrir o sistema interno; colegas do mesmo setor acessam normalmente.

## Hipóteses
1. Senha expirada ou conta bloqueada
2. Usuário fora do grupo de permissão do sistema
3. Cache/cookie corrompido no navegador
4. Problema de rede na estação

## Testes
- Outro usuário loga na mesma estação: acessa (rede e estação ok)
- O usuário afetado testa em outra estação: continua negado (problema segue a conta)
- Consulta no banco (`sql/consultas-suporte.sql`, consulta 1): conta ativa, mas sem o grupo do sistema

## Causa raiz
Na troca de setor, o usuário foi removido dos grupos antigos e o grupo do sistema interno não foi incluído no novo perfil de acesso.

## Solução
1. Adicionar o usuário ao grupo correto, com aprovação do gestor
2. Registrar a alteração no chamado (quem aprovou, quando, qual grupo)

## Prevenção
Checklist de mudança de setor passa a listar os sistemas por função; revisão trimestral de contas e grupos.
