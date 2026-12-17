# Incidente: computador muito lento ao iniciar

## Sintoma
Estação leva vários minutos para ficar utilizável após o login; usuário relata "travando em tudo" na primeira meia hora.

## Hipóteses
1. Disco cheio ou HD mecânico com problema
2. Programas demais iniciando com o Windows
3. Antivírus em varredura completa no horário de pico
4. Pouca memória para a carga de trabalho

## Testes
- Inventário da estação (`powershell/inventario.ps1`): disco com menos de 5% livre
- Gerenciador de Tarefas: disco em 100% nos primeiros minutos, vários itens na inicialização
- Saúde do disco (SMART): sem erros

## Causa raiz
Disco quase cheio somado a muitos programas de inicialização; o Windows passava os primeiros minutos paginando e atualizando caches.

## Solução
1. Limpeza de arquivos temporários e downloads antigos (com o usuário)
2. Desativar inicialização automática do que não é essencial
3. Mover arquivos de trabalho para a pasta de rede

## Prevenção
Alerta quando o disco passa de 85% de uso; imagem padrão da estação já sai com inicialização enxuta.
